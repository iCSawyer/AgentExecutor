"""Split the AgentExecutor row of Table 3 over the three agents (Section 7 of analysis/README.md).

Reads the run outputs of the GitHub release (agentexecutor_outputs.tar.gz) and results/.
For each agent: LLM invocations and cost come from info.model_stats of trajectory.json, tokens from
the usage block of each LLM response, and time from the first and last message timestamps.
Means use all snippets of the dataset as the denominator, so the agent rows add up to Table 3.

Usage: python analysis/efficiency_breakdown.py <path to agentexecutor_outputs>
"""
import json
import sys
from pathlib import Path

RESULTS = Path(__file__).resolve().parent.parent / "results"
AGENTS = (("env_agent", "EnvAgent"), ("analyzer_agent", "RefAgent"), ("cov_agent", "EvoAgent"))


def agent_stats(path: Path) -> dict:
    t = json.loads(path.read_text())
    stats = t["info"]["model_stats"]
    times = [m["timestamp"] for m in t["messages"] if m.get("timestamp") is not None]
    prompt = completion = cached = 0
    for m in t["messages"]:
        usage = (m.get("extra") or {}).get("response", {}).get("usage") if m["role"] == "assistant" else None
        if usage:
            prompt += usage.get("prompt_tokens") or 0
            completion += usage.get("completion_tokens") or 0
            cached += (usage.get("prompt_tokens_details") or {}).get("cached_tokens") or 0
    return {
        "calls": stats["api_calls"],
        "cost": stats["instance_cost"],
        "time": (max(times) - min(times)) if times else 0.0,
        "prompt_tokens": prompt,
        "cached_tokens": cached,
        "completion_tokens": completion,
    }


def main() -> None:
    outputs = Path(sys.argv[1]) / "outputs"
    for ds, label in (("open-source", "Open-Source Functions"), ("so", "Stack Overflow Snippets")):
        rows = json.loads((RESULTS / f"agentexecutor_{ds}.json").read_text())
        n = len(rows)
        total = {k: 0.0 for k in ("calls", "cost", "time", "prompt_tokens", "cached_tokens", "completion_tokens")}
        print(f"{label} (n={n})")
        print(f"  {'Agent':<10}{'ran on':>10}{'# Call':>9}{'Cost (1e-2 $)':>15}{'Time (s)':>10}"
              f"{'Prompt tok':>12}{'Cached tok':>12}{'Compl. tok':>12}")
        for agent, name in AGENTS:
            acc = {k: 0.0 for k in total}
            ran = 0
            for r in rows:
                f = outputs / ds / r["output_dir"] / agent / "trajectory.json"
                if f.is_file():
                    ran += 1
                    for k, v in agent_stats(f).items():
                        acc[k] += v
            for k in total:
                total[k] += acc[k]
            print(f"  {name:<10}{ran:>6}/{n:<4}{acc['calls'] / n:>9.2f}{acc['cost'] / n * 100:>15.2f}"
                  f"{acc['time'] / n:>10.2f}{acc['prompt_tokens'] / n:>12,.0f}{acc['cached_tokens'] / n:>12,.0f}"
                  f"{acc['completion_tokens'] / n:>12,.0f}")
        elapsed = sum(r["elapsed_seconds"] for r in rows) / n
        print(f"  {'Other':<10}{'':>10}{'':>9}{'':>15}{elapsed - total['time'] / n:>10.2f}")
        print(f"  {'Total':<10}{'':>10}{total['calls'] / n:>9.2f}{total['cost'] / n * 100:>15.2f}{elapsed:>10.2f}"
              f"{total['prompt_tokens'] / n:>12,.0f}{total['cached_tokens'] / n:>12,.0f}"
              f"{total['completion_tokens'] / n:>12,.0f}")
        print("  Other = time outside the agents (environment setup, coverage runs, orchestration).")
        print()


if __name__ == "__main__":
    main()
