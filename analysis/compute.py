"""Compute the tables of analysis/README.md (Sections 2 to 6) from analysis/data and results/.

Usage: python analysis/compute.py
"""
import json
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
RESULTS = HERE.parent / "results"
OUTLIER = "snippet_364"  # excluded from Time* (Section 3)


def load(name):
    return json.loads((DATA / name).read_text())


def load_results(tool):
    rows = {}
    for ds in ("so", "open-source"):
        rows.update({r["id"]: r for r in json.loads((RESULTS / f"{tool}_{ds}.json").read_text())})
    return rows


def coverage(rows):
    """S-C, C-C and FER of a list of {single_best_coverage, cumulative_coverage} records.

    A run without coverage data (value None) counts as 0.
    """
    n = len(rows)
    sb = [r["single_best_coverage"] or 0.0 for r in rows]
    cc = [r["cumulative_coverage"] or 0.0 for r in rows]
    return sum(sb) / n, sum(cc) / n, sum(c >= 1.0 for c in cc) / n


def line(label, values, fmt="{:.2f}"):
    print(f"  {label:<26}" + "  ".join(fmt.format(v) for v in values))


def branch_coverage():
    print("Section 2: line coverage (all snippets) and branch coverage (snippets with branches)")
    ae_line, tx_line = load_results("agentexecutor"), load_results("treefix")
    rows = load("branch_coverage.json")
    for ds, label in (("so", "Stack Overflow"), ("open-source", "Open-Source")):
        ids = [r["id"] for r in rows if r["dataset"] == ds]
        paired = [r for r in rows if r["dataset"] == ds
                  and r["agentexecutor"]["total_branches"] > 0 and r["treefix"]["total_branches"] > 0]

        def sb(tool):
            return statistics.mean(r[tool]["single_best_branch_coverage"] or 0.0 for r in paired)

        tx_l = statistics.mean(tx_line[i]["single_best_coverage"] for i in ids)
        ae_l = statistics.mean(ae_line[i]["single_best_coverage"] for i in ids)
        tx_b, ae_b = sb("treefix"), sb("agentexecutor")
        print(f"  {label}: n_line={len(ids)} n_branch={len(paired)}")
        print(f"    Treefix        line={tx_l:.2f}  branch={tx_b:.2f}")
        print(f"    AgentExecutor  line={ae_l:.2f} ({(ae_l / tx_l - 1) * 100:+.1f}%)  "
              f"branch={ae_b:.2f} ({(ae_b / tx_b - 1) * 100:+.1f}%)")


def preinstallation():
    print("Section 3: package pre-installation (5% subset)")
    rows = load("preinstallation.json")
    keys = (("original", "Original configuration"), ("no_preinstallation", "No pre-installation"))
    timed = [r for r in rows if all(r[k]["cumulative_coverage"] is not None for k, _ in keys)]
    print(f"  {'Config':<26}S-C   C-C   FER   Time   Time*")
    for key, label in keys:
        sc, cc, fer = coverage([r[key] for r in rows])
        t = statistics.mean(r[key]["elapsed_seconds"] for r in timed)
        t_star = statistics.mean(r[key]["elapsed_seconds"] for r in timed if r["id"] != OUTLIER)
        print(f"  {label:<26}{sc:.2f}  {cc:.2f}  {fer:.2f}  {t:.1f}  {t_star:.1f}")


def mixed_model():
    print("Section 4: mixed-model vs same-model configuration (5% subset)")
    rows = load("mixed_model.json")
    print(f"  {'Config':<26}S-C   C-C   FER")
    for key, label in (("mixed_model", "Mixed model"), ("same_model", "Same model")):
        line(label, coverage([r[key] for r in rows]))


def repeated_runs():
    print("Section 5: repeated runs (5% subset)")
    rows = load("repeated_runs.json")
    print(f"  {'Run':<26}S-C   C-C   FER")
    runs = []
    for key, label in (("run1", "Run 1"), ("run2", "Run 2"), ("run3", "Run 3")):
        runs.append(coverage([r[key] for r in rows]))
        line(label, runs[-1])
    means = [statistics.mean(col) for col in zip(*runs)]
    stds = [statistics.stdev(col) for col in zip(*runs)]
    print(f"  {'Mean (±Std)':<26}" + "  ".join(f"{m:.2f} (±{s:.2f})" for m, s in zip(means, stds)))


def selfpico():
    print("Section 6: SelfPiCo, Treefix and AgentExecutor with GPT-5 mini (5% subset)")
    ids = [x for x in (DATA / "subset_5pct.txt").read_text().split() if x]
    sp = {r["id"]: r for r in load("selfpico_subset.json")}
    tx, ae = load_results("treefix"), load_results("agentexecutor")
    print(f"  {'Approach':<26}S-C   FER")
    for label, rows in (("SelfPiCo", sp), ("Treefix", tx), ("AgentExecutor", ae)):
        sc, _, fer = coverage([rows[i] for i in ids])
        line(label, (sc, fer))


def main():
    for f in (branch_coverage, preinstallation, mixed_model, repeated_runs, selfpico):
        f()
        print()


if __name__ == "__main__":
    main()
