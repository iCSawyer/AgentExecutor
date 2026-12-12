import json
import os
import re
import shutil
import subprocess
import traceback
from pathlib import Path
from typing import Any

import yaml
from litellm import completion
from minisweagent.agents.default import DefaultAgent, NonTerminatingException, TerminatingException
from minisweagent.agents.interactive import InteractiveAgent
from minisweagent.environments.local import LocalEnvironment
from minisweagent.models import get_model
from minisweagent.run.utils.save import save_traj
from lge.cov_util_v2 import find_cov_set_from_folder


os.environ.setdefault("OPENROUTER_API_KEY", "YOUR_API_KEY")


def GuardedAgent(
    base_agent_cls: type[DefaultAgent],
    check_venv: bool,
    check_coverage: bool,
    min_best_coverage: float | None = None,
    check_batch_coverage_improvement: bool = False,
) -> type[DefaultAgent]:
    """
    GuardedAgent(InteractiveAgent) -> GuardedInteractiveAgent
    GuardedAgent(DefaultAgent) -> GuardedDefaultAgent

    checks: when agent wants to finish, trigger the checks.
    """

    class _GuardedAgent(base_agent_cls):
        _FINISH_MARKERS = {
            "MINI_SWE_AGENT_FINAL_OUTPUT",
            "COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT",
        }

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self._batch_coverage_guard_triggered = False

        def _check(self):
            if check_venv:
                cwd = self.env.config.cwd or str(Path.cwd())
                if not (Path(cwd) / "venv").is_dir():
                    raise NonTerminatingException("No `venv/` found.")
            if check_coverage:
                cwd = self.env.config.cwd or str(Path.cwd())
                cov_json_dir = Path(cwd) / "tools"
                coverage_json_files = list(cov_json_dir.glob("*_coverage.json"))
                if not any(f.is_file() for f in coverage_json_files):
                    raise NonTerminatingException(
                        "No `*_coverage.json` file found. Please use `venv/bin/python tools/tool_compute_coverage.py <filename>` to compute the coverage again."
                    )
                    
            if check_batch_coverage_improvement:
                cwd = self.env.config.cwd or str(Path.cwd())
                summary_path = Path(cwd) / "generation" / "batch_coverage_summary.json"
                message = None
                
                # get and compare
                if not summary_path.is_file():
                    message = (
                        "The file `generation/batch_coverage_summary.json` does not exist. "
                        "Please run `venv/bin/python tools/tool_compute_coverage.py batch ./generation` before finishing."
                    )
                else:
                    with summary_path.open("r", encoding="utf-8") as f:
                        batch_summary = json.load(f)
                    best_coverage_raw = batch_summary.get("best_coverage")
                    try:
                        best_coverage = float(best_coverage_raw)
                    except (TypeError, ValueError):
                        message = (
                            "The batch coverage summary does not contain any valid numeric coverage yet. "
                            "Please refine the generator and recompute batch coverage before finishing."
                        )
                    else:
                        if best_coverage <= min_best_coverage: # type: ignore
                            message = (
                                "The batch coverage summary did not beat the best seed coverage "
                                f"({best_coverage:.5f} <= {min_best_coverage:.5f}). "
                                "Please refine the generator and recompute batch coverage before finishing."
                            )

                # raise exception if message is not None
                if message is not None:
                    if not self._batch_coverage_guard_triggered:
                        self._batch_coverage_guard_triggered = True
                        raise NonTerminatingException(message)
                    raise TerminatingException(message)

        def has_finished(self, output: dict[str, str]):
            lines = output.get("output", "").lstrip().splitlines(keepends=True)
            wants_finish = bool(lines and lines[0].strip() in self._FINISH_MARKERS)
            if wants_finish:
                ### MAIN LOGIC
                self._check()
            return super().has_finished(output)

    _GuardedAgent.__name__ = f"Guarded{base_agent_cls.__name__}"
    return _GuardedAgent


def CoverageTrackedAnalyzerAgent(base_agent_cls: type[DefaultAgent]) -> type[DefaultAgent]:
    class _CoverageTrackedAnalyzerAgent(base_agent_cls):
        def __init__(self, *args, analyzer_no_improve_window: int = 0, **kwargs):
            self.analyzer_no_improve_window = max(0, analyzer_no_improve_window)
            super().__init__(*args, **kwargs)

            # Find saved_results.jsonl in the analyzer tool directory; each round reads newly added coverage from it.
            cwd = self.env.config.cwd
            assert cwd is not None, "Analyzer agent requires env.config.cwd to be set."
            env_path = Path(cwd) / "tools" / ".metadata" / ".env"
            assert env_path.is_file(), f"Missing analyzer env file: {env_path}"
            output_dir = ""
            for line in env_path.read_text(encoding="utf-8").splitlines():
                if line.startswith("SINGLE_OUTPUT_DIR="):
                    output_dir = line.split("=", 1)[1].strip()
                    break
            assert output_dir, f"SINGLE_OUTPUT_DIR is missing in {env_path}"
            self._saved_results_path = Path(output_dir) / "saved_results.jsonl"

            # Keep the minimal analyzer-specific state without touching mini-swe-agent's original messages.
            self._coverage_rounds: list[dict[str, Any]] = []
            self._pruning_events: list[dict[str, Any]] = []
            self._best_coverage: float | None = None
            self._best_round_index: int | None = None
            self._current_patience = 0
            self._pending_round_assistant_message_index: int | None = None
            self._pending_round_saved_results_offset: int | None = None
            self._original_model_query = self.model.query

            # Keep mini-swe-agent's query/get_observation flow unchanged; drop invisible messages only right before sending to the model.
            self.model.query = lambda messages, **kwargs: self._original_model_query(
                self._filter_messages_for_query(messages),
                **kwargs,
            )

        # Extra sidecar metadata for trajectory persistence; this is not a mini-swe-agent override hook.
        def get_trajectory_metadata(self) -> dict[str, Any]:
            return {
                "coverage_tracking": {
                    "patience": self.analyzer_no_improve_window,
                    "best_coverage": self._best_coverage,
                    "current_patience": self._current_patience,
                    "rounds": self._coverage_rounds,
                    "pruning_events": self._pruning_events,
                }
            }

        # Override mini-swe-agent's add_message():
        # An assistant message marks the start of a round, and the first following user message ends and settles that round immediately.
        def add_message(self, role: str, content: str, **kwargs):
            super().add_message(role, content, **kwargs)
            message_index = len(self.messages) - 1

            # Record the assistant message index at round start, along with the coverage file offset at that time.
            if role == "assistant":
                assert self._pending_round_assistant_message_index is None, (
                    "A new assistant message arrived before the previous analyzer round was closed."
                )
                self._pending_round_assistant_message_index = message_index
                self._pending_round_saved_results_offset = (
                    self._saved_results_path.stat().st_size if self._saved_results_path.exists() else 0
                )
                return

            # Only a user message following an assistant message ends a round; initial system/user messages and isolated messages do not participate in round accounting.
            if role != "user" or self._pending_round_assistant_message_index is None:
                return

            assert self._pending_round_saved_results_offset is not None, (
                "Analyzer round ended without a saved_results offset."
            )
            self._record_round(
                assistant_message_index=self._pending_round_assistant_message_index,
                user_message_index=message_index,
                saved_results_offset=self._pending_round_saved_results_offset,
            )
            self._pending_round_assistant_message_index = None
            self._pending_round_saved_results_offset = None

        def _read_new_saved_results(self, start_offset: int) -> list[dict[str, Any]]:
            # If the coverage file does not exist, treat this round as having no new coverage records.
            if not self._saved_results_path.exists():
                return []

            # Read only the portion appended after the start of this round.
            with self._saved_results_path.open("r", encoding="utf-8") as f:
                f.seek(start_offset)
                lines = f.readlines()

            # Skip blank lines; the remaining content is assumed to be valid JSON objects.
            entries: list[dict[str, Any]] = []
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                obj = json.loads(line)
                assert isinstance(obj, dict), "Each saved_results.jsonl entry must be a JSON object."
                entries.append(obj)
            return entries

        @staticmethod
        def _extract_numeric_coverages(entries: list[dict[str, Any]]) -> list[float]:
            # Extract all numeric coverage values from the new saved_results entries; the next step keeps only the maximum.
            coverages: list[float] = []
            for entry in entries:
                raw_coverage_data = entry.get("coverage_data")
                if isinstance(raw_coverage_data, str):
                    raw_coverage_data = json.loads(raw_coverage_data)

                coverage_items = raw_coverage_data if isinstance(raw_coverage_data, list) else [raw_coverage_data]
                for item in coverage_items:
                    assert isinstance(item, dict), "Each coverage_data item must be a JSON object."
                    coverages.append(float(item["coverage_percentage"]))
            return coverages

        def _record_round(
            self,
            *,
            assistant_message_index: int,
            user_message_index: int,
            saved_results_offset: int,
        ) -> None:
            # Each assistant->user round maps to exactly one coverage state: a number or null.
            round_index = len(self._coverage_rounds) + 1

            # This round considers only newly appended saved_results entries; use the highest numeric coverage if any, otherwise record null.
            new_entries = self._read_new_saved_results(saved_results_offset)
            numeric_coverages = self._extract_numeric_coverages(new_entries)
            coverage = max(numeric_coverages) if numeric_coverages else None
            improved = False

            # Write the base sidecar data for this round first, then fill in the best/patience outcomes.
            round_data: dict[str, Any] = {
                "round_index": round_index,
                "assistant_message_index": assistant_message_index,
                "user_message_index": user_message_index,
                "coverage": coverage,
                "improved": False,
                "best_coverage_after_round": self._best_coverage,
                "patience_after_round": self._current_patience,
                "pruned_after_round": None,
            }
            self._coverage_rounds.append(round_data)

            # Before the first numeric coverage appears, only record the round; do not accumulate patience.
            if coverage is not None and (self._best_coverage is None or coverage > self._best_coverage):
                improved = True
                self._best_coverage = coverage
                self._best_round_index = round_index
                self._current_patience = 0
            elif self._best_coverage is not None:
                self._current_patience += 1

            # Once the patience threshold is reached, emit a pruning event at the end of this round; actual pruning takes effect on the next query.
            if (
                self.analyzer_no_improve_window > 0
                and self._best_round_index is not None
                and self._current_patience >= self.analyzer_no_improve_window
            ):
                pruned_round_indices, message_index_start, message_index_end = self._apply_pruning(
                    trigger_round_index=round_index,
                    anchor_best_round_index=self._best_round_index,
                    current_user_message_index=user_message_index,
                )
                if pruned_round_indices:
                    self._pruning_events.append(
                        {
                            "trigger_round_index": round_index,
                            "anchor_best_round_index": self._best_round_index,
                            "pruned_round_indices": pruned_round_indices,
                            "message_index_start": message_index_start,
                            "message_index_end": message_index_end,
                        }
                    )
                    self._current_patience = 0

            # Record the post-round outcome for easier trajectory inspection.
            round_data["improved"] = improved
            round_data["best_coverage_after_round"] = self._best_coverage
            round_data["patience_after_round"] = self._current_patience

        def _apply_pruning(
            self,
            *,
            trigger_round_index: int,
            anchor_best_round_index: int,
            current_user_message_index: int,
        ) -> tuple[list[int], int, int]:
            # First mark rounds at the round level: every unpruned round after the best round is assigned to the current pruning event.
            pruned_round_indices: list[int] = []
            for round_data in self._coverage_rounds:
                if round_data["round_index"] <= anchor_best_round_index or round_data["pruned_after_round"] is not None:
                    continue
                round_data["pruned_after_round"] = trigger_round_index
                pruned_round_indices.append(round_data["round_index"])

            # Then convert round-level pruning into a message index range for filtering context on the next query.
            anchor_round = self._coverage_rounds[anchor_best_round_index - 1]
            message_index_start = anchor_round["user_message_index"] + 1
            prior_message_ends = [
                event["message_index_end"]
                for event in self._pruning_events
                if event["anchor_best_round_index"] == anchor_best_round_index
            ]
            if prior_message_ends:
                message_index_start = max(message_index_start, max(prior_message_ends) + 1)

            return pruned_round_indices, message_index_start, current_user_message_index

        def _filter_messages_for_query(self, messages: list[dict[str, Any]]) -> list[dict[str, Any]]:
            # Always keep raw messages; this only decides which messages are visible to the LLM on the next query.
            if not self._pruning_events:
                return messages

            # Filter out all messages that already fall within a pruning event range.
            filtered_messages: list[dict[str, Any]] = []
            for index, message in enumerate(messages):
                if any(
                    event["message_index_start"] <= index <= event["message_index_end"]
                    for event in self._pruning_events
                ):
                    continue
                filtered_messages.append(message)
            return filtered_messages

    _CoverageTrackedAnalyzerAgent.__name__ = f"CoverageTracked{base_agent_cls.__name__}"
    return _CoverageTrackedAnalyzerAgent


class MyAgent:
    def __init__(
        self,
        agent_type: type[DefaultAgent],
        conf_base_path: str = "/workspace/RLExecutor/mini/configuration",
        conf_yaml_path: str = "env_agent.yaml",
        evaluation_directory: str | None = None,
        backbone_llm: str | None = None,
        step_limit: int | None = None,
        agent_kwargs: dict[str, Any] | None = None,
    ):
        # Load the agent/model/environment configuration file.
        config_file = Path(conf_base_path) / conf_yaml_path
        with open(config_file, "r") as f:
            self.agent_config = yaml.safe_load(f)
        self.model_config = self.agent_config.get("model", {}) or {}
        self.env_config = self.agent_config.get("environment", {}) or {}
        self.evaluation_directory = evaluation_directory
        self.backbone_llm = backbone_llm
        self.step_limit = step_limit
        self.agent_kwargs = agent_kwargs or {}

        # Override a few YAML settings with runtime arguments.
        if evaluation_directory:
            self.env_config["cwd"] = evaluation_directory
        if backbone_llm:
            self.model_config["model_name"] = backbone_llm
        if step_limit:
            self.agent_config.setdefault("agent", {})["step_limit"] = step_limit

        # Initialize the underlying model, environment, and agent.
        self.model = get_model(config=self.model_config)
        self.env = LocalEnvironment(**self.env_config)
        self.agent = agent_type(
            model=self.model,
            env=self.env,
            **(self.agent_config.get("agent", {}) | self.agent_kwargs),
        )

        # Store the results of a single run for later unified persistence.
        self.run_results = {
            "exit_status": None,
            "result": None,
            "extra_info": None,
        }

    def run_agent(self, task: str):
        exit_status, result, extra_info = None, None, None
        try:
            exit_status, result = self.agent.run(task)
        except Exception as e:
            traceback_str = traceback.format_exc()
            print(f"Error processing task: {e}\n{traceback_str}")
            exit_status, result = type(e).__name__, str(e)
            extra_info = {"traceback": traceback_str}
        except BaseException as e:
            exit_status, result = type(e).__name__, str(e)
            extra_info = {"traceback": traceback.format_exc()}
            # raise
        finally:
            self.run_results = {
                "exit_status": exit_status,
                "result": result,
                "extra_info": extra_info,
            }
        return self.run_results

    def save_results(self, output_dir: str):
        """
        1. trajectory
        """
        # If the agent provides extra trajectory sidecar metadata, write it into the top-level JSON as well.
        extra_top_level: dict[str, Any] = {}
        metadata_getter = getattr(self.agent, "get_trajectory_metadata", None)
        if callable(metadata_getter):
            extra_top_level = metadata_getter()

        # save trajectory
        save_traj(
            self.agent,
            Path(output_dir) / "trajectory.json",
            exit_status=self.run_results["exit_status"],
            result=self.run_results["result"],
            extra_info=self.run_results["extra_info"],
            **extra_top_level,
        )  # type: ignore[arg-type]

        # save directory, but exclude any folder named 'venv'
        def ignore_venv(dir, files):
            return ["venv"] if "venv" in files else []

        shutil.copytree(self.env.config.cwd, Path(output_dir) / "main_directory", ignore=ignore_venv)


class CovAgent:
    """
    input: a set of prefix
    output: best prefix that can cover the most lines of code
    """

    def __init__(self, evaluation_directory: str, generated_prefixes_dir: str, old_code_path: str):
        self.evaluation_directory = evaluation_directory
        self.generated_prefixes_dir = generated_prefixes_dir
        self.old_code_path = old_code_path
        self.old_code = open(old_code_path, "r").read()
        self.best_coverage = -1
        self.best_coverage_program = ""

    def _prompt_llm(
        self,
        prefix: str,
        model: str = "openrouter/openai/gpt-5-nano",
    ) -> str:
        """input: prefix, output: a program generator"""

        prompt = f"""
Generate a generator.

{prefix}
{self.old_code}
"""
        response = completion(
            model=model,
            messages=[{"role": "user", "content": prompt}],
        )
        # return response.choices[0].message.content  # type: ignore
        return """
```python
program = "print(1)"
with open("generator.py", "w") as f:
    f.write(program)
```
"""

    def run_agent(self, prefix_set: list):
        for prefix in prefix_set:
            llm_output = self._prompt_llm(prefix)
            self._extract_and_run_and_compute_coverage(llm_output)

    def _extract_and_run_and_compute_coverage(
        self,
        llm_output: str,
    ):
        save_dir = os.path.join(self.evaluation_directory, "generated_prefixes")

        # 1. extract generator program and save
        pattern = r"```(?:python|py)?\s*\n?(.*?)```"
        matches = re.findall(pattern, llm_output, re.DOTALL)
        assert matches, "No code block found in the llm output"
        generator_program = matches[-1].strip()
        with open(os.path.join(save_dir, "generator.py"), "w") as f:
            f.write(generator_program)

        # 2. run generator program
        # In theory, this should save into the current directory as program_1, program_2, ...
        _ = subprocess.run(
            [
                os.path.join(self.evaluation_directory, "venv/bin/python"),
                os.path.join(save_dir, "generator.py"),
            ],
            check=True,
        )

        # 3. compute coverage
        for py_file in os.listdir(save_dir):
            if py_file.endswith(".py") and py_file != "generator.py":
                coverage_out = ""
                result = subprocess.run(
                    [
                        os.path.join(self.evaluation_directory, "venv/bin/python"),
                        os.path.join(self.evaluation_directory, "tool_compute_coverage.py"),
                        os.path.join(save_dir, py_file),
                    ],
                    check=False,
                    capture_output=True,
                    text=True,
                )
                if result.stdout != "":
                    coverage_out += result.stdout
                if result.stderr != "":
                    coverage_out += result.stderr

                # check coverage result
                matches = re.findall(r"The coverage is\s*(0\.\d+)", coverage_out)
                assert matches, "No coverage result found in the output"
                coverage_percentage = float(matches[0])
                if coverage_percentage > self.best_coverage:
                    self.best_coverage = coverage_percentage
                    self.best_coverage_program = py_file


if __name__ == "__main__":
    cov_agent = CovAgent(evaluation_directory=".", generated_prefixes_dir=".", old_code_path=".")
