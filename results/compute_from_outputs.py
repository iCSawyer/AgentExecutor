"""Recompute the per-snippet results in results/ from the run outputs of the GitHub release.

AgentExecutor (agentexecutor_outputs.tar.gz):
  coverage from analyzer_agent/ and cov_agent/ saved_results.jsonl; LLM invocations and cost from
  info.model_stats of each trajectory.json; time from the END line of the batch logs.
Treefix (treefix_outputs.tar.gz):
  coverage from coverage.jsonl of each snippet; time, cost, and LLM invocations from the run logs.

S-C is the highest coverage of one evaluated program. C-C is the union of the covered lines of all
evaluated programs, divided by the number of lines of the snippet.

Usage:
  python results/compute_from_outputs.py --agentexecutor <agentexecutor_outputs> --treefix <treefix_outputs>
"""
import argparse
import collections
import json
import re
from pathlib import Path

RESULTS = Path(__file__).resolve().parent
DATASETS = ("so", "open-source")


def coverage(items):
    covs = [float(i["coverage_percentage"]) for i in items if i.get("coverage_percentage") is not None]
    totals = [int(i["total_lines"]) for i in items if i.get("total_lines")]
    lines = set()
    for i in items:
        lines.update(i.get("covered_lines") or [])
    return (max(covs) if covs else 0.0), (len(lines) / max(totals) if totals else 0.0)


def agentexecutor(root: Path, ds: str) -> dict:
    durations = collections.defaultdict(set)
    for log in (root / "logs" / ds).glob("*.log"):
        for m in re.finditer(r"END dataset=\S+ project=(\S+) idx=(\d+) .*?duration_seconds=(\d+)", log.read_text(errors="replace")):
            sid = f"snippet_{m.group(2)}" if ds == "so" else f"{m.group(1)}_body_{m.group(2)}"
            durations[sid].add(float(m.group(3)))
    out = {}
    for r in json.loads((RESULTS / f"agentexecutor_{ds}.json").read_text()):
        run = root / "outputs" / ds / r["output_dir"]
        items, calls, cost = [], 0, 0.0
        for agent in ("env_agent", "analyzer_agent", "cov_agent"):
            traj = run / agent / "trajectory.json"
            if traj.is_file():
                stats = json.loads(traj.read_text())["info"]["model_stats"]
                calls += stats["api_calls"]
                cost += stats["instance_cost"]
            saved = run / agent / "saved_results.jsonl"
            if agent != "env_agent" and saved.is_file():
                for line in saved.read_text().splitlines():
                    if line.strip():
                        data = json.loads(line)["coverage_data"]
                        data = json.loads(data) if isinstance(data, str) else data
                        items += data if isinstance(data, list) else [data]
        sb, cc = coverage(items)
        out[r["id"]] = {"single_best_coverage": sb, "cumulative_coverage": cc, "llm_invocations": calls,
                        "llm_cost_usd": cost, "elapsed_seconds": durations.get(r["id"], set())}
    return out


def treefix(root: Path, ds: str) -> dict:
    blocks = collections.defaultdict(list)
    for log in (root / "logs" / ds).glob("*.log"):
        cost, calls = 0.0, 0
        for line in log.read_text(errors="replace").splitlines():
            if "Logging starts" in line:
                cost, calls = 0.0, 0
            m = re.search(r"\[\[cost for 10\]\] \$([0-9.]+)", line)
            if m:
                cost += float(m.group(1))
                calls += 10
            m = re.match(r"\[runner\] Sample end:\s+(\S+) .*\(elapsed ([0-9.]+)s\)", line)
            if m:
                blocks[m.group(1)].append((float(m.group(2)), cost, calls))
    out = {}
    for r in json.loads((RESULTS / f"treefix_{ds}.json").read_text()):
        f = root / "outputs" / ds / r["id"] / "coverage.jsonl"
        items = [json.loads(x) for x in f.read_text().splitlines() if x.strip()]
        sb, cc = coverage(items)
        out[r["id"]] = {"single_best_coverage": sb, "cumulative_coverage": cc, "blocks": blocks.get(r["id"], [])}
    return out


def check(tool: str, ds: str, computed: dict) -> None:
    bad = []
    for r in json.loads((RESULTS / f"{tool}_{ds}.json").read_text()):
        c = computed[r["id"]]
        ok = abs(c["single_best_coverage"] - r["single_best_coverage"]) < 1e-9
        ok &= abs(c["cumulative_coverage"] - r["cumulative_coverage"]) < 1e-9
        if tool == "agentexecutor":
            ok &= c["llm_invocations"] == r["llm_invocations"] and abs(c["llm_cost_usd"] - r["llm_cost_usd"]) < 1e-6
            ok &= r["elapsed_seconds"] in c["elapsed_seconds"]
        else:
            ok &= any(abs(t - r["elapsed_seconds"]) < 1e-4 and abs(cost - r["llm_cost_usd"]) < 1e-6
                      and n == r["llm_invocations"] for t, cost, n in c["blocks"])
        if not ok:
            bad.append(r["id"])
    total = len(computed)
    print(f"{tool:<14} {ds:<12} {total - len(bad)}/{total} snippets match results/{tool}_{ds}.json")
    if bad:
        print(f"  different: {', '.join(bad)}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--agentexecutor", type=Path, help="extracted agentexecutor_outputs folder")
    parser.add_argument("--treefix", type=Path, help="extracted treefix_outputs folder")
    args = parser.parse_args()
    for ds in DATASETS:
        if args.agentexecutor:
            check("agentexecutor", ds, agentexecutor(args.agentexecutor, ds))
        if args.treefix:
            check("treefix", ds, treefix(args.treefix, ds))


if __name__ == "__main__":
    main()
