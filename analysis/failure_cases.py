"""Counts for the failure-case discussion (Section 8 of analysis/README.md).

Usage: python analysis/failure_cases.py [path to agentexecutor_outputs]
Without the outputs path, only the counts from results/ are printed.
"""
import json
import sys
from pathlib import Path

RESULTS = Path(__file__).resolve().parent.parent / "results"


def load(tool, ds):
    return json.loads((RESULTS / f"{tool}_{ds}.json").read_text())


def main() -> None:
    outputs = Path(sys.argv[1]) / "outputs" if len(sys.argv) > 1 else None
    for ds, label in (("so", "Stack Overflow Snippets"), ("open-source", "Open-Source Functions")):
        print(label)
        for tool, name in (("treefix", "Treefix"), ("agentexecutor", "AgentExecutor")):
            rows = load(tool, ds)
            partial = sum(r["cumulative_coverage"] < 1.0 for r in rows)
            zero = sum(r["cumulative_coverage"] == 0.0 for r in rows)
            print(f"  {name:<14} snippets={len(rows)}  not fully executed={partial}  zero coverage={zero}")
        if outputs:
            limit = 0
            for r in load("agentexecutor", ds):
                f = outputs / ds / r["output_dir"] / "analyzer_agent" / "trajectory.json"
                if f.is_file() and json.loads(f.read_text())["info"].get("exit_status") == "LimitsExceeded":
                    limit += 1
            print(f"  RefAgent runs that used the full step limit (70): {limit}")
        print()


if __name__ == "__main__":
    main()
