"""Compute the AgentExecutor and Treefix rows of Table 2 and Table 3 from the per-sample results.

Usage: python results/compute_tables.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = (("Treefix", "treefix"), ("AgentExecutor", "agentexecutor"))
DATASETS = (("Stack Overflow Snippets", "so"), ("Open-Source Functions", "open-source"))


def load(tool, dataset):
    return json.loads((HERE / f"{tool}_{dataset}.json").read_text())


def mean(values):
    values = list(values)
    return sum(values) / len(values)


def effectiveness(rows):
    """Return S-C, C-C and FER (share of snippets with a cumulative coverage of 1.0)."""
    return (
        mean(r["single_best_coverage"] for r in rows),
        mean(r["cumulative_coverage"] for r in rows),
        mean(r["cumulative_coverage"] >= 1.0 for r in rows),
    )


def efficiency(rows):
    """Return the mean time (s), cost (10^-2 USD) and number of LLM invocations per snippet."""
    return (
        mean(r["elapsed_seconds"] for r in rows),
        mean(r["llm_cost_usd"] for r in rows) * 100,
        mean(r["llm_invocations"] for r in rows),
    )


def main():
    print("Table 2: S-C / C-C / FER")
    for label, dataset in DATASETS:
        for name, tool in TOOLS:
            rows = load(tool, dataset)
            sc, cc, fer = effectiveness(rows)
            print(f"  {label:<24} {name:<14} n={len(rows):<5} S-C={sc:.2f}  C-C={cc:.2f}  FER={fer:.2f}")

    print("Table 3: time (s) / cost (10^-2 USD) / # LLM invocations")
    for label, dataset in reversed(DATASETS):
        for name, tool in TOOLS:
            rows = load(tool, dataset)
            t, c, n = efficiency(rows)
            print(f"  {label:<24} {name:<14} n={len(rows):<5} time={t:.2f}  cost={c:.2f}  calls={n:.2f}")


if __name__ == "__main__":
    main()
