# Supplementary Analysis

| Section | Script |
| --- | --- |
| 1. Dataset characterization | `python analysis/dataset_statistics.py` |
| 2. Branch coverage | `python analysis/compute.py` |
| 3. Package pre-installation | `python analysis/compute.py` |
| 4. Mixed-model configuration | `python analysis/compute.py` |
| 5. Repeated experiments | `python analysis/compute.py` |
| 6. SelfPiCo with the same backbone LLM | `python analysis/compute.py` |
| 7. Efficiency breakdown by agent | `python analysis/efficiency_breakdown.py <agentexecutor_outputs>` |
| 8. Failure cases | `python analysis/failure_cases.py <agentexecutor_outputs>` |

`<agentexecutor_outputs>` is the extracted `agentexecutor_outputs.tar.gz` of the GitHub release.
Sections 3 to 6 use a random 5% subset of the two datasets (73 snippets: 10 per open-source project and 23 Stack Overflow snippets, `data/subset_5pct.txt`).
The per-snippet data of each section is in `data/`.

## 1. Dataset Characterization

| Dataset | Source |
| --- | --- |
| Stack Overflow Snippets | 462 code snippets from answers to Python questions on Stack Overflow |
| Open-Source Functions | 1,000 function bodies, 200 from each of black, flask, pandas, scrapy, and tensorflow |

Lines of code of the original snippets, without blank lines, comments, and docstrings:

| Dataset | # Snippets | Total LoC | Mean | Median | Std | Min | Max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Open-Source Functions | 1,000 | 9,709 | 9.71 | 6 | 12.68 | 0 | 157 |
| – black | 200 | 2,985 | 14.93 | 9 | 19.30 | 0 | 157 |
| – flask | 200 | 1,428 | 7.14 | 4 | 8.76 | 1 | 53 |
| – pandas | 200 | 2,030 | 10.15 | 7 | 12.11 | 0 | 102 |
| – scrapy | 200 | 1,211 | 6.05 | 4 | 5.90 | 0 | 27 |
| – tensorflow | 200 | 2,055 | 10.28 | 7 | 11.33 | 1 | 82 |
| Stack Overflow Snippets | 462 | 3,454 | 7.48 | 4 | 11.65 | 0 | 139 |
| Total | 1,462 | 13,163 | 9.00 | 5 | 12.40 | 0 | 157 |

## 2. Branch Coverage

We execute each evaluated program of each approach again under `coverage.py --branch` and count the branches in the snippet.
Per snippet, we take the highest branch coverage of one program.
The comparison uses the snippets that have branches (150 Stack Overflow snippets, 438 open-source functions).

| Approach | SO-Line | SO-Branch | OpenSource-Line | OpenSource-Branch |
| --- | ---: | ---: | ---: | ---: |
| Treefix | 0.79 | 0.61 | 0.79 | 0.56 |
| AgentExecutor (Ours) | 0.94 (+19.9%) | 0.72 (+16.5%) | 0.90 (+13.8%) | 0.65 (+16.9%) |

AgentExecutor shows similar improvements in line coverage and branch coverage.

## 3. Package Pre-Installation

AgentExecutor without package pre-installation:

| Config | S-C | C-C | FER | Time (s) | Time* (s) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original configuration | 0.88 | 0.90 | 0.81 | 255.7 | 181.2 |
| No pre-installation | 0.90 | 0.92 | 0.82 | 180.1 | 179.3 |

Time* does not include `snippet_364` (5,544 seconds in the original configuration, because of congestion on the LLM server).
The two configurations give comparable coverage and Time*.

## 4. Mixed-Model Configuration

AgentExecutor uses GPT-5 nano for EnvAgent to decrease time and cost.
On the [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/models?intelligence=artificial-analysis-intelligence-index&models=gpt-5-mini-minimal%2Cgpt-5-nano-minimal), GPT-5 nano has a lower score than GPT-5 mini (13.8 < 20.7, minimal reasoning effort).
"Same model" uses GPT-5 mini for all three agents.

| Config | S-C | C-C | FER |
| --- | ---: | ---: | ---: |
| Mixed model (original) | 0.88 | 0.90 | 0.81 |
| Same model | 0.89 | 0.91 | 0.84 |

## 5. Repeated Experiments

All agents use minimal reasoning effort and temperature 0.0. We run AgentExecutor three times. Run 1 is the run in the paper.

| Run | S-C | C-C | FER |
| --- | ---: | ---: | ---: |
| Run 1 | 0.88 | 0.90 | 0.81 |
| Run 2 | 0.91 | 0.93 | 0.85 |
| Run 3 | 0.90 | 0.92 | 0.82 |
| Mean (±Std) | 0.90 (±0.01) | 0.91 (±0.01) | 0.83 (±0.02) |

## 6. SelfPiCo with the Same Backbone LLM

SelfPiCo with GPT-5 mini, the backbone model of AgentExecutor and Treefix.

| Approach | S-C | FER |
| --- | ---: | ---: |
| SelfPiCo | 0.64 | 0.51 |
| Treefix | 0.76 | 0.68 |
| AgentExecutor (Ours) | 0.88 | 0.81 |

## 7. Efficiency Breakdown by Agent

The AgentExecutor row of Table 3, divided among the three agents. Each value is a mean over all snippets of the dataset.
"Ran on" is the number of snippets on which the agent ran. "Other" is the time outside the agents.

Open-Source Functions (1,000 snippets):

| Agent | Model | Ran on | # Call | Cost (10^-2 $) | Time (s) | Prompt tokens | Completion tokens |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EnvAgent | GPT-5 nano | 995 | 9.74 | 0.12 | 21.17 | 25,239 | 1,557 |
| RefAgent | GPT-5 mini | 985 | 16.90 | 3.40 | 137.12 | 195,147 | 9,224 |
| EvoAgent | GPT-5 mini | 237 | 9.52 | 1.96 | 51.62 | 267,108 | 2,928 |
| Other | – | – | – | – | 11.73 | – | – |
| Total | – | – | 36.16 | 5.48 | 221.64 | 487,494 | 13,709 |

Stack Overflow Snippets (462 snippets):

| Agent | Model | Ran on | # Call | Cost (10^-2 $) | Time (s) | Prompt tokens | Completion tokens |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EnvAgent | GPT-5 nano | 459 | 6.98 | 0.07 | 20.67 | 13,350 | 915 |
| RefAgent | GPT-5 mini | 453 | 9.85 | 1.47 | 89.29 | 78,949 | 4,076 |
| EvoAgent | GPT-5 mini | 53 | 4.30 | 0.79 | 34.46 | 102,405 | 1,203 |
| Other | – | – | – | – | 11.15 | – | – |
| Total | – | – | 21.13 | 2.33 | 155.56 | 194,704 | 6,194 |

- RefAgent has the largest part of the cost (62–63%) and of the time (57–62%).
- EnvAgent makes 27–33% of the LLM invocations but has only 2–3% of the cost.
- EvoAgent runs on 23.7% of the open-source functions and 11.5% of the Stack Overflow snippets.

## 8. Failure Cases

| Dataset | Approach | Not fully executed | Zero coverage |
| --- | --- | ---: | ---: |
| Stack Overflow Snippets (462) | Treefix | 152 | 48 |
| | AgentExecutor | 40 | 14 |
| Open-Source Functions (1,000) | Treefix | 322 | 50 |
| | AgentExecutor | 199 | 39 |

- **Snippets that only raise an exception.** `flask_body_193` is the body of an abstract method: `raise NotImplementedError`. Both approaches give coverage 0.
- **Early termination of an agent.** In `flask_body_380`, EnvAgent submitted at step 6 of 70, with `NameError: name 'self' is not defined`. RefAgent continued and reached coverage 0.88 (Treefix: 0.65). AgentExecutor gives agent-friendly feedback (for example, in the coverage tool) to decrease such cases.
- **Complex contexts.** Some snippets need many related objects, such as framework objects in specific states. RefAgent used all 70 steps in 36 runs (Stack Overflow) and 142 runs (open-source).
