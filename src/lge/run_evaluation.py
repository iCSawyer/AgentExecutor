import json
import os
import shutil
import subprocess
from datetime import datetime

from minisweagent.agents.interactive import InteractiveAgent
from minisweagent.agents.default import DefaultAgent

from lge.my_arguments import arguments
from lge.agent_utils import (
    MyAgent,
    GuardedAgent,
    CovAgent,
    CoverageTrackedAnalyzerAgent,
)
from l3.Util import get_undefined_variables_and_attributes
from lge.cov_util_v2 import find_cov_set_with_coverage_from_folder

# import litellm
# litellm._turn_on_debug()


def print_log(msg: str) -> None:
    s = ""
    s += "=" * 30 + "\n"
    s += f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {msg.strip()}\n"
    s += "=" * 30 + "\n"
    print(s)


class EvaluationDirectoryPreparer:
    PHASE_ORDER = ("env", "analyzer", "cov")
    VALID_PHASES = set(PHASE_ORDER)
    PHASE_OUTPUT_DIR = {
        "env": "env_agent",
        "analyzer": "analyzer_agent",
        "cov": "cov_agent",
    }
    RERUN_SNAPSHOT_REL_PATH = {
        "analyzer": os.path.join("env_agent", "main_directory"),
        "cov": os.path.join("analyzer_agent", "main_directory"),
    }

    def __init__(
        self,
        rerun: bool,
        rerun_directory: str,
        ori_code_path: str,
        instrumented_code_path: str,
        artifact_dir: str,
        evaluation_dir: str,
        single_output_dir: str,
        project: str,
        is_suffix: bool,
    ):
        self.rerun = rerun
        self.rerun_directory = rerun_directory
        self.ori_code_path = ori_code_path
        self.instrumented_code_path = instrumented_code_path
        self.artifact_dir = artifact_dir
        self.evaluation_dir = evaluation_dir
        self.single_output_dir = single_output_dir
        self.project = project
        self.is_suffix = is_suffix

    def copy_previous_phase_outputs_for_rerun(
        self, target_phase: str, single_output_dir: str
    ) -> None:
        if target_phase not in self.PHASE_ORDER:
            raise ValueError(f"Unsupported phase value: {target_phase}")

        target_idx = self.PHASE_ORDER.index(target_phase)
        for phase in self.PHASE_ORDER[:target_idx]:
            agent_dir_name = self.PHASE_OUTPUT_DIR[phase]
            source_dir = os.path.join(self.rerun_directory, agent_dir_name)
            target_dir = os.path.join(single_output_dir, agent_dir_name)

            if not os.path.isdir(source_dir):
                raise FileNotFoundError(
                    f"Missing rerun phase directory: {source_dir}. "
                    f"`rerun_directory` must contain previous phase outputs."
                )

            shutil.copytree(
                source_dir,
                target_dir,
                dirs_exist_ok=True,
                ignore=self._ignore_venv,
            )

    @staticmethod
    def _ignore_venv(_dir: str, entries: list[str]) -> list[str]:
        return ["venv"] if "venv" in entries else []

    def _reset_evaluation_directory(self) -> None:
        os.makedirs(self.evaluation_dir, exist_ok=True)
        for name in os.listdir(self.evaluation_dir):
            path = os.path.join(self.evaluation_dir, name)
            if os.path.ismount(path):
                continue
            if os.path.isdir(path) and not os.path.islink(path):
                shutil.rmtree(path)
            else:
                os.unlink(path)

    def _restore_previous_phase_snapshot_if_needed(self, phase: str) -> bool:
        if phase == "env" or not self.rerun:
            return False

        # find the snapshot directory
        snapshot_rel_path = self.RERUN_SNAPSHOT_REL_PATH.get(phase)
        assert (
            snapshot_rel_path is not None
        ), f"Missing snapshot_rel_path for phase {phase}"
        source_dir = os.path.join(self.rerun_directory, snapshot_rel_path)
        assert os.path.isdir(
            source_dir
        ), f"Missing rerun snapshot directory: {source_dir}. `rerun_directory` must be a run root directory."

        # copy the snapshot to the evaluation directory
        self._reset_evaluation_directory()
        shutil.copytree(
            source_dir,
            self.evaluation_dir,
            dirs_exist_ok=True,
            ignore=self._ignore_venv,
        )
        self._manage_venv()

        return True

    def _manage_venv(self) -> None:

        package_map = {
            "black": "black==23.1.0",
            "flask": "Flask==2.2.3",
            "keras": "keras==2.12.0",
            "libcst": "libcst==0.4.0",
            "numpy": "numpy==1.23.5",
            "tensorflow": "tensorflow==2.12.0",
        }
        project_key = self.project.lower()
        project_package = package_map.get(project_key)
        if project_package is None:
            packages = []
            # raise ValueError(f"Unsupported project `{self.project}`. Expected one of {sorted(package_map)}.")
        else:
            packages = [project_package]

        # install default packages
        packages.append("libcst==0.4.0")
        packages.append("numpy==1.23.5")
        packages.append("pandas==1.5.3")

        venv_dir = os.path.join(self.evaluation_dir, "venv")
        subprocess.run(
            ["uv", "venv", venv_dir, "--python", "3.8", "--seed"],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        print("install...", flush=True)
        subprocess.run(
            [
                "uv",
                "pip",
                "install",
                "--python",
                venv_dir,
                *packages,
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        print("install OK", flush=True)

    def prepare_env_directory(self) -> None:
        # 1. create evaluation directory
        self._reset_evaluation_directory()

        # 2. manage env
        self._manage_venv()

        # 3. copy old code to code.py
        shutil.copy(self.ori_code_path, os.path.join(self.evaluation_dir, "code.py"))

    def prepare_analyzer_directory(self) -> None:
        # self._manage_venv()

        # 1. del code.py
        os.remove(os.path.join(self.evaluation_dir, "code.py"))

        # 2. copy tools directory
        tools_dir = os.path.join(self.evaluation_dir, "tools")
        shutil.copytree(
            os.path.join(self.artifact_dir, "tools"),
            os.path.join(self.evaluation_dir, "tools"),
        )

        # 2.1 replace tool_compute_coverage.py based on suffix mode and remove extra variants
        if self.is_suffix:
            shutil.copy(
                "/workspace/RLExecutor/.for_evaluation/tools/tool_compute_coverage_with_suffix.py",
                os.path.join(tools_dir, "tool_compute_coverage.py"),
            )
        else:
            shutil.copy(
                "/workspace/RLExecutor/.for_evaluation/tools/tool_compute_coverage.py",
                os.path.join(tools_dir, "tool_compute_coverage.py"),
            )
        for extra in (
            "tool_compute_coverage_with_suffix.py",
            "tool_compute_coverage_binary_feedback.py",
        ):
            extra_path = os.path.join(tools_dir, extra)
            if os.path.exists(extra_path):
                os.remove(extra_path)

        # 3. copy ori_code, instrumented_code to directory; and old_code.py to evaluation directory
        shutil.copy(
            self.instrumented_code_path,
            os.path.join(tools_dir, ".metadata", "instrumented_code.py"),
        )
        shutil.copy(
            self.ori_code_path, os.path.join(tools_dir, ".metadata", "ori_code.py")
        )
        shutil.copy(
            self.ori_code_path, os.path.join(self.evaluation_dir, "old_code.py")
        )

        # 4. process old_code, ori_code, instrumented_code
        for code_path in [
            os.path.join(self.evaluation_dir, "old_code.py"),
            os.path.join(tools_dir, ".metadata", "ori_code.py"),
            os.path.join(tools_dir, ".metadata", "instrumented_code.py"),
        ]:
            with open(code_path, "r") as f:
                code_py_content = f.read()
            with open(code_path, "w") as f:
                f.write("# ===== BEGIN OF CODE =====\n")
                f.write(
                    CodePreprocessor.process_code_from_str(code_py_content).rstrip()
                )
                f.write("\n# ===== END OF CODE =====\n")

        # 5. Write single_output_dir into .env
        env_path = os.path.join(tools_dir, ".metadata", ".env")
        with open(env_path, "w", encoding="utf-8") as f:
            f.write(
                f"SINGLE_OUTPUT_DIR={os.path.join(self.single_output_dir, 'analyzer_agent')}\n"
            )

    def prepare_cov_directory(self) -> None:
        """
        Delete new_code.py if it exists in the evaluation directory.
        """
        # self._manage_venv()

        tools_dir = os.path.join(self.evaluation_dir, "tools")
        if os.path.isdir(tools_dir):
            for entry in os.listdir(tools_dir):
                if not entry.startswith("tmp"):
                    continue
                entry_path = os.path.join(tools_dir, entry)
                if os.path.isfile(entry_path):
                    os.remove(entry_path)

        new_code_path = os.path.join(self.evaluation_dir, "new_code.py")
        if os.path.exists(new_code_path):
            os.remove(new_code_path)
        os.makedirs(os.path.join(self.evaluation_dir, "generation"), exist_ok=True)

        # replace tool_compute_coverage.py with binary feedback version and remove extra variants
        shutil.copy(
            "/workspace/RLExecutor/.for_evaluation/tools/tool_compute_coverage_binary_feedback.py",
            os.path.join(self.evaluation_dir, "tools", "tool_compute_coverage.py"),
        )
        for extra in (
            "tool_compute_coverage_with_suffix.py",
            "tool_compute_coverage_binary_feedback.py",
        ):
            extra_path = os.path.join(self.evaluation_dir, "tools", extra)
            if os.path.exists(extra_path):
                os.remove(extra_path)

        env_path = os.path.join(self.evaluation_dir, "tools", ".metadata", ".env")
        with open(env_path, "w", encoding="utf-8") as f:
            f.write(
                f"SINGLE_OUTPUT_DIR={os.path.join(self.single_output_dir, 'cov_agent')}\n"
            )

    def prepare(self, phase: str) -> str:
        if phase not in self.VALID_PHASES:
            raise ValueError(
                f"Invalid phase `{phase}`. Expected one of {sorted(self.VALID_PHASES)}."
            )

        self._restore_previous_phase_snapshot_if_needed(phase=phase)

        if phase == "env":
            self.prepare_env_directory()
        elif phase == "analyzer":
            self.prepare_analyzer_directory()
        elif phase == "cov":
            self.prepare_cov_directory()

        return self.evaluation_dir


class CodePreprocessor:
    @classmethod
    def process_code_from_file(cls, code_path: str) -> None:
        with open(code_path, "r") as f:
            code = f.read()
        processed_code = cls.process_code_from_str(code)
        with open(code_path, "w") as f:
            f.write(processed_code)

    @classmethod
    def process_code_from_str(cls, code: str) -> str:
        # lines = code.splitlines()
        # indented = "\n".join(f"    {line}" if line else "    " for line in lines)
        # code = f"def fun():\n{indented}\n"
        return code


def analyzer_reached_full_coverage(analyzer_agent_output_dir: str) -> bool:
    try:
        saved_results_path = os.path.join(
            analyzer_agent_output_dir, "saved_results.jsonl"
        )
        with open(saved_results_path, "r", encoding="utf-8") as f:
            coverages = []
            for line in f:
                if not line.strip():
                    continue
                entry = json.loads(line)
                coverage_data = entry["coverage_data"]
                if isinstance(coverage_data, str):
                    coverage_data = json.loads(coverage_data)
                coverage_item = (
                    coverage_data[0]
                    if isinstance(coverage_data, list)
                    else coverage_data
                )
                coverages.append(float(coverage_item["coverage_percentage"]))
            max_coverage = max(coverages)
        return max_coverage == 1.0
    except Exception as e:
        print_log(
            f"Error when checking analyzer coverage: {e}. Will not skip cov phase."
        )
        return False


def prepare_evaluation_directory(
    phase: str,
    rerun: bool,
    rerun_directory: str,
    ori_code_path: str,
    instrumented_code_path: str,
    artifact_dir: str,
    evaluation_dir: str,
    single_output_dir: str,
    project: str,
    is_suffix: bool,
):
    preparer = EvaluationDirectoryPreparer(
        rerun=rerun,
        rerun_directory=rerun_directory,
        ori_code_path=ori_code_path,
        instrumented_code_path=instrumented_code_path,
        artifact_dir=artifact_dir,
        evaluation_dir=evaluation_dir,
        single_output_dir=single_output_dir,
        project=project,
        is_suffix=is_suffix,
    )
    return preparer.prepare(phase=phase)


def run_env_phase(
    args, env_agent_output_dir: str, preparer: EvaluationDirectoryPreparer
) -> str:
    print_log("Running env phase...")

    # 1 create env_agent_output_dir && prepare env directory
    os.makedirs(env_agent_output_dir, exist_ok=True)
    print(f"[makedirs][env_agent] {env_agent_output_dir}")
    evaluation_dir = preparer.prepare(phase="env")

    # 2 add content to code.py
    if args.dataset == "open-source":
        pass
    elif args.dataset == "so":
        pass

    # 3 agent configuration
    env_agent = MyAgent(
        agent_type=GuardedAgent(
            InteractiveAgent if args.agent_type == "interactive" else DefaultAgent,
            check_venv=True,
            check_coverage=False,
        ),
        conf_yaml_path=args.env_agent_conf_yaml_path,
        evaluation_directory=evaluation_dir,
        step_limit=70,
    )

    # 4 run agent
    try:
        env_agent.run_agent("")
    finally:
        env_agent.save_results(env_agent_output_dir)

    return evaluation_dir


def run_analyzer_phase(
    args,
    analyzer_agent_output_dir: str,
    preparer: EvaluationDirectoryPreparer,
) -> str:
    print_log("Running analyzer phase...")

    # 1 create analyzer_agent_output_dir && prepare analyzer directory
    os.makedirs(analyzer_agent_output_dir, exist_ok=True)
    print(f"[makedirs][analyzer_agent] {analyzer_agent_output_dir}")
    evaluation_dir = preparer.prepare(phase="analyzer")

    # 2 get static analysis result
    code_path = os.path.join(evaluation_dir, "old_code.py")
    with open(code_path, "r") as f:
        code_py_content = f.read()
    undefined_variables, undefined_attributes = get_undefined_variables_and_attributes(
        code_py_content
    )
    static_analysis_result_str = (
        f"variables: {undefined_variables}; attributes: {undefined_attributes}"
    )

    # 3 add content to old_code.py
    if args.dataset == "so":
        pass
    elif args.dataset == "open-source":
        pass

    # 4 agent configuration
    analyzer_base_agent_type = GuardedAgent(
        InteractiveAgent if args.agent_type == "interactive" else DefaultAgent,
        check_venv=False,
        check_coverage=True,
    )
    if args.analyzer_no_improve_window > 0:
        analyzer_agent_type = CoverageTrackedAnalyzerAgent(analyzer_base_agent_type)
        analyzer_agent_kwargs = {
            "analyzer_no_improve_window": args.analyzer_no_improve_window
        }
    else:
        analyzer_agent_type = analyzer_base_agent_type
        analyzer_agent_kwargs = {}

    analyzer_agent = MyAgent(
        agent_type=analyzer_agent_type,
        # conf_yaml_path="analyzer_agent_so.yaml",
        conf_yaml_path=args.analyzer_agent_conf_yaml_path,
        evaluation_directory=evaluation_dir,
        step_limit=70,
        agent_kwargs=analyzer_agent_kwargs,
    )

    # 5 run agent
    try:
        analyzer_agent.run_agent(static_analysis_result_str)
    finally:
        analyzer_agent.save_results(analyzer_agent_output_dir)

    return evaluation_dir


def run_cov_phase(
    args,
    cov_agent_output_dir: str,
    analyzer_agent_output_dir: str,
    preparer: EvaluationDirectoryPreparer,
) -> None:
    print_log("Running cov phase...")

    # 1 create cov_agent_output_dir && prepare cov directory
    os.makedirs(cov_agent_output_dir, exist_ok=True)
    print(f"[makedirs][cov_agent] {cov_agent_output_dir}")
    evaluation_dir = preparer.prepare(phase="cov")
    # generated_prefixes_dir = os.path.join(evaluation_dir, "generated_prefixes")

    # 2. get the prefix set
    if not preparer.is_suffix:
        try:
            prefix_set = find_cov_set_with_coverage_from_folder(
                analyzer_agent_output_dir,
                n=args.cov_prefix_limit,
            )
            best_seed_coverage = max(
                (float(coverage_percentage) for _, coverage_percentage in prefix_set),
                default=float("-inf"),
            )
            str_cov_set = "\n".join(
                [
                    f"## Prefix {i + 1} (Coverage: {coverage_percentage:.5f})\n```python\n{prefix}\n```"
                    for i, (prefix, coverage_percentage) in enumerate(prefix_set)
                ]
            )
        except Exception as e:
            print_log(f"Failed to load analyzer seeds: {e}")
            best_seed_coverage = float("-inf")
            str_cov_set = "Previous step failed. Please analyze by yourself without relying on analyzer seeds."
    else:
        prefix_suffix_set = find_cov_set_with_coverage_from_folder(
            analyzer_agent_output_dir,
            n=args.cov_prefix_limit,
            is_suffix=True,
        )
        best_seed_coverage = max(
            (
                float(coverage_percentage)
                for _, _, coverage_percentage in prefix_suffix_set
            ),
            default=float("-inf"),
        )
        str_cov_set = "\n".join(
            [
                (
                    f"## Prefix {i + 1} (Coverage: {coverage_percentage:.5f})\n```python\n{prefix}\n```\n"
                    f"## Suffix {i + 1}\n```python\n{suffix}\n```"
                )
                for i, (prefix, suffix, coverage_percentage) in enumerate(
                    prefix_suffix_set
                )
            ]
        )

    # 3. initalize the cov agent
    cov_agent = MyAgent(
        agent_type=GuardedAgent(
            InteractiveAgent if args.agent_type == "interactive" else DefaultAgent,
            check_venv=False,
            check_coverage=False,
            min_best_coverage=best_seed_coverage,
            check_batch_coverage_improvement=True,
        ),
        conf_yaml_path=args.cov_agent_conf_yaml_path,
        evaluation_directory=evaluation_dir,
        step_limit=70,
    )

    generation_dir = os.path.join(evaluation_dir, "generation")
    # 4. run the cov agent
    try:
        cov_agent.run_agent(str_cov_set)
        subprocess.run(
            [
                os.path.join(evaluation_dir, "venv/bin/python"),
                os.path.join(evaluation_dir, "tools", "tool_compute_coverage.py"),
                "batch",
                generation_dir,
            ],
            check=True,
        )
        with open(
            os.path.join(generation_dir, "batch_coverage_summary.json"),
            "r",
            encoding="utf-8",
        ) as f:
            batch_coverage_summary = json.load(f)
        print(
            "Best coverage summary:",
            json.dumps(batch_coverage_summary["best_entry"], ensure_ascii=False),
        )
    finally:
        cov_agent.save_results(cov_agent_output_dir)


def run_evaluation_pipeline(args) -> None:
    single_output_dir = os.path.join(
        args.output_directory,
        f"{args.instance_id}-{datetime.now().strftime('%m%d%H%M%S')}",
    )
    os.makedirs(single_output_dir, exist_ok=True)
    print(f"[makedirs][single_output] {single_output_dir}")

    preparer = EvaluationDirectoryPreparer(
        rerun=args.rerun,
        rerun_directory=args.rerun_directory,
        ori_code_path=args.original_code_path,
        instrumented_code_path=args.instrumented_code_path,
        artifact_dir=args.artifact_directory,
        evaluation_dir=args.evaluation_directory,
        single_output_dir=single_output_dir,
        project=args.project,
        is_suffix=args.suffix,
    )

    if args.rerun:
        preparer.copy_previous_phase_outputs_for_rerun(
            target_phase=args.phase,
            single_output_dir=single_output_dir,
        )

    env_output_dir = os.path.join(single_output_dir, "env_agent")
    analyzer_output_dir = os.path.join(single_output_dir, "analyzer_agent")
    cov_output_dir = os.path.join(single_output_dir, "cov_agent")

    if args.phase == "env":
        run_env_phase(args, env_output_dir, preparer)
    elif args.phase == "analyzer":
        if not args.rerun:
            run_env_phase(args, env_output_dir, preparer)
        run_analyzer_phase(args, analyzer_output_dir, preparer)
    elif args.phase == "cov":
        if not args.rerun:
            run_env_phase(args, env_output_dir, preparer)
            run_analyzer_phase(args, analyzer_output_dir, preparer)
        if analyzer_reached_full_coverage(analyzer_output_dir):
            print("Analyzer phase already reached full coverage. Skipping cov phase.")
            return
        run_cov_phase(args, cov_output_dir, analyzer_output_dir, preparer)
    else:
        raise ValueError(f"Unsupported phase value: {args.phase}")


def main() -> None:
    args = arguments()
    print_log(f"[{args.dataset}--{args.project}--{args.instance_id}]")
    run_evaluation_pipeline(args)


if __name__ == "__main__":
    main()
