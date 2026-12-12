# [ASE'26] AgentExecutor: Partial Code Execution via Agentic Context Generation

This is the replication package of the ASE 2026 paper
"AgentExecutor: Partial Code Execution via Agentic Context Generation"
([arXiv:2608.05959](https://arxiv.org/abs/2608.05959)).
An archived copy is on [Zenodo](https://zenodo.org/records/19247590).

The package contains:

- the code of AgentExecutor and the agent configurations, including prompts;
- the two datasets;
- the per-snippet results of AgentExecutor and Treefix (Table 2 and Table 3);
- the run outputs of AgentExecutor and Treefix (release assets);
- supplementary analyses (`analysis/`).

## Repository Layout

| Path | Content |
| --- | --- |
| `src/lge/` | AgentExecutor pipeline and agent wrappers |
| `src/l3/` | instrumentation and coverage utilities from Treefix |
| `src/mini-swe-agent/` | local copy of the agent scaffold [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent) |
| `mini/configuration/` | YAML configurations (prompts, models) of the three agents |
| `.for_evaluation/tools/` | coverage tools that the agents call |
| `scripts/` | batch scripts for the two datasets |
| `datasets/` | the two datasets |
| `results/` | per-snippet results and the scripts that compute them |
| `analysis/` | supplementary analyses (see [`analysis/README.md`](analysis/README.md)) |

In the code, EnvAgent, RefAgent, and EvoAgent have the names `env`, `analyzer`, and `cov`.
Their prompts are in `mini/configuration/`: `1_env_agent_open-source.yaml`,
`2_analyzer_agent_open-source.yaml`, and `3_cov_agent_open-source.yaml`.

## Datasets

We use the two datasets of Treefix, with the same processing.

| Dataset | Snippets | Files |
| --- | --- | --- |
| Stack Overflow Snippets | 462 | `datasets/so/snippet_<idx>.py` |
| Open-Source Functions | 1,000 | `datasets/open-source/<project>/bodies/body_<idx>.py` |

Each `.py` file is the instrumented snippet. The `.py.orig` file is the original snippet.
`datasets/so_snippets_dataset.txt` and `datasets/popular_projects_snippets_dataset.txt` list the snippets.

## Results

`results/` has one JSON file for each approach and dataset:

- `agentexecutor_so.json`, `agentexecutor_open-source.json`
- `treefix_so.json`, `treefix_open-source.json` (Treefix with GPT-5 mini)

Each record is one snippet:

| Field | Meaning |
| --- | --- |
| `id` | `snippet_<idx>` (Stack Overflow) or `<project>_body_<idx>` (open-source) |
| `single_best_coverage` | coverage of the best prefix (S-C) |
| `cumulative_coverage` | coverage of the union of all prefixes (C-C) |
| `elapsed_seconds` | time for the full process of the snippet |
| `llm_cost_usd` | cost of all LLM invocations |
| `llm_invocations` | number of LLM invocations |
| `output_dir` | AgentExecutor only: the run folder in the run outputs |

A snippet is a full execution (FER) if its cumulative coverage is 1.0.
To compute the AgentExecutor and Treefix rows of Table 2 and Table 3:

```bash
python results/compute_tables.py
```

## Run Outputs

Download `agentexecutor_outputs.tar.gz` and its `.sha256` file from the
[GitHub release](https://github.com/iCSawyer/AgentExecutor/releases), then extract the archive:

```bash
sha256sum -c agentexecutor_outputs.tar.gz.sha256
tar -xzf agentexecutor_outputs.tar.gz
```

The archive has one run for each snippet:

```text
agentexecutor_outputs/
  outputs/<so|open-source>/<output_dir>/
    env_agent/trajectory.json
    analyzer_agent/trajectory.json
    analyzer_agent/saved_results.jsonl
    cov_agent/trajectory.json         # only if EvoAgent ran
    cov_agent/saved_results.jsonl
  logs/<so|open-source>/*.log         # batch logs (duration of each snippet)
```

- `trajectory.json`: the messages of one agent. `info.model_stats` gives its cost and LLM invocations.
- `saved_results.jsonl`: one evaluated prefix per line, with its coverage data.

## Treefix Outputs

Download `treefix_outputs.tar.gz` and its `.sha256` file from the same release:

```bash
sha256sum -c treefix_outputs.tar.gz.sha256
tar -xzf treefix_outputs.tar.gz
```

The archive has the outputs of Treefix for each snippet:

```text
treefix_outputs/
  outputs/<so|open-source>/<id>/
    <name>.py, <name>.py.orig                 # the snippet (instrumented and original)
    <name>_<stage>_<i>[_<j>].py               # generated programs (prefix + snippet): initial, refine, guide
    <name>_<stage>_<i>[_<j>].py_execution_log.txt
    *_openai_gpt-5-mini.csv                   # LLM prompts, responses, and token counts
    coverage.jsonl                            # coverage of each generated program
  logs/<so|open-source>/*.log                 # run logs (time and LLM cost of each sample)
```

Each line of `coverage.jsonl` is one generated program:
`candidate`, `file`, `covered_lines`, `total_lines`, and `coverage_percentage`.

## Recompute the Results from the Outputs

To compute the values in `results/` from the two archives and compare them:

```bash
python results/compute_from_outputs.py \
    --agentexecutor agentexecutor_outputs --treefix treefix_outputs
```

## Supplementary Analysis

See [`analysis/README.md`](analysis/README.md).

## Installation

Requirements:

- Linux
- Python 3.10 or 3.11
- [`uv`](https://github.com/astral-sh/uv) on `PATH` (each snippet runs in its own Python 3.8 virtual environment)
- an `OPENROUTER_API_KEY`

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip uv
python -m pip install -e ".[dev]"
export OPENROUTER_API_KEY=...
```

The configurations use these models through OpenRouter and litellm:

| Agent | Model |
| --- | --- |
| EnvAgent | `openrouter/openai/gpt-5-nano` |
| RefAgent | `openrouter/openai/gpt-5-mini` |
| EvoAgent | `openrouter/openai/gpt-5-mini` |

The step limit is 70 for each agent. The patience for dynamic pruning is 10.

## Running AgentExecutor

The code uses fixed paths under `/workspace`, as in our Docker environment
(`/workspace/RLExecutor` is a working name of this repository).
To use the same paths:

```bash
ln -s "$(pwd)" /workspace/RLExecutor
mkdir -p /workspace/Evaluation/main_directory /workspace/Evaluation/outputs
cp -r datasets /workspace/Evaluation/datasets
```

To run one snippet (all three phases):

```bash
python -m lge.run_evaluation --phase cov --dataset so --project None --idx 3 \
    --agent_type default \
    --output_directory /workspace/Evaluation/outputs/ \
    --evaluation_directory /workspace/Evaluation/main_directory/
```

To run a full dataset:

```bash
bash scripts/final_so_all.sh
bash scripts/final_open-source_all.sh
```

`scripts/final_all_datasets_need_to_run.sh` lists the snippets of each dataset.
Each run writes `/workspace/Evaluation/outputs/<dataset>_<project>_<idx>-<timestamp>/`
with the layout of the run outputs above. The batch logs go to `/workspace/Evaluation/logs/`.

## Citation

```bibtex
@inproceedings{chen2026agentexecutor,
  title     = {AgentExecutor: Partial Code Execution via Agentic Context Generation},
  author    = {Chen, Junkai and Yang, Chengran and Hu, Xing and Li, Zhenhao and Xia, Xin and Lo, David},
  booktitle = {Proceedings of the 41st IEEE/ACM International Conference on Automated Software Engineering (ASE)},
  year      = {2026}
}
```

This package uses code and data from Treefix and mini-SWE-agent:

```bibtex
@inproceedings{souza2025treefix,
  title     = {Treefix: Enabling Execution with a Tree of Prefixes},
  author    = {Souza, Beatriz and Pradel, Michael},
  booktitle = {2025 IEEE/ACM 47th International Conference on Software Engineering (ICSE)},
  pages     = {751--751},
  year      = {2025}
}

@article{yang2024swe,
  title   = {SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering},
  author  = {Yang, John and Jimenez, Carlos E and Wettig, Alexander and Lieret, Kilian and Yao, Shunyu and Narasimhan, Karthik and Press, Ofir},
  journal = {Advances in Neural Information Processing Systems},
  volume  = {37},
  pages   = {50528--50652},
  year    = {2024}
}
```

## License

MIT (see `LICENSE`). `src/mini-swe-agent/` keeps its own MIT license.
