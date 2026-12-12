#!/usr/bin/env python3
"""Size and lines of code (LoC) of the two datasets (Section 1 of analysis/README.md).

LoC metrics per snippet:

* ``total``      -- all physical lines.
* ``non_blank``  -- lines with at least one non-whitespace character.
* ``sloc``       -- non-blank lines without comments (docstrings kept).
* ``sloc_nodoc`` -- ``sloc`` without docstrings. Table 1 of the paper uses this metric.
* ``probes``     -- coverage probes (``_l_(`` lines) in the instrumented ``.py`` file.

Usage:
    python analysis/dataset_statistics.py                      # summary of sloc_nodoc
    python analysis/dataset_statistics.py --metric probes
    python analysis/dataset_statistics.py --out-dir out/       # also per-snippet CSV and JSON
"""

from __future__ import annotations

import argparse
import ast
import csv
import io
import json
import statistics
import sys
import tokenize
import warnings
from dataclasses import dataclass, asdict
from pathlib import Path

warnings.filterwarnings("ignore", category=SyntaxWarning)

# Dataset root, relative to this script.
DEFAULT_DATASETS_ROOT = Path(__file__).resolve().parents[1] / "datasets"

# manifest file -> (dataset label, directory holding the snippets, manifest prefix
# to strip). The manifests store paths as they looked in the original release, so
# the leading component is rewritten onto the local layout.
MANIFESTS = [
    ("open-source", "popular_projects_snippets_dataset.txt",
     "./popular_projects_snippets_dataset/", "open-source"),
    ("so", "so_snippets_dataset.txt", "./so_snippets_dataset/", "so"),
]

METRICS = ("total", "non_blank", "sloc", "sloc_nodoc", "probes")


@dataclass
class SnippetLoc:
    """LOC measurements for a single snippet file."""

    dataset: str
    project: str
    snippet: str
    path: str
    total: int
    non_blank: int
    sloc: int
    sloc_nodoc: int
    probes: int
    tokenize_ok: bool
    ast_ok: bool


def strip_comments(source: str) -> tuple[str, bool]:
    """Return ``source`` with comments removed, plus whether tokenize succeeded.

    If tokenize fails, only whole-line comments are removed.
    """
    try:
        tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        kept = [ln for ln in source.splitlines() if not ln.lstrip().startswith("#")]
        return "\n".join(kept), False

    lines = source.splitlines()
    # Blank out each comment token in place so surrounding code keeps its line.
    for tok in tokens:
        if tok.type != tokenize.COMMENT:
            continue
        (row, col) = tok.start
        lines[row - 1] = lines[row - 1][:col]
    return "\n".join(lines), True


def docstring_lines(source: str) -> tuple[set[int], bool]:
    """1-based line numbers occupied by docstrings, and whether the AST parsed.

    A docstring is any bare string-expression statement, at any nesting depth.
    Snippets that do not parse alone are parsed again inside a ``def``.
    """
    for candidate, offset in (
        (source, 0),
        ("def _f():\n" + "\n".join("    " + ln for ln in source.splitlines()), -1),
    ):
        try:
            tree = ast.parse(candidate)
        except (SyntaxError, ValueError):
            continue
        covered: set[int] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) \
                    and isinstance(node.value.value, str):
                end = node.end_lineno or node.lineno
                covered.update(range(node.lineno + offset, end + offset + 1))
        return covered, True
    return set(), False


def count_probes(path: Path) -> int:
    """Number of coverage probes: lines starting with ``_l_(``.

    Same rule as ``l3.Util.count_lines``.
    """
    if not path.is_file():
        return 0
    return sum(1 for ln in path.read_text(encoding="utf-8", errors="replace").splitlines()
               if ln.strip().startswith("_l_("))


def measure(path: Path, instrumented_path: Path) -> tuple[int, int, int, int, int, bool, bool]:
    """Return all five LOC metrics plus the two parser-success flags."""
    source = path.read_text(encoding="utf-8", errors="replace")
    lines = source.splitlines()
    total = len(lines)
    non_blank = sum(1 for ln in lines if ln.strip())

    decommented, tokenize_ok = strip_comments(source)
    dec_lines = decommented.splitlines()
    sloc = sum(1 for ln in dec_lines if ln.strip())

    doc_lines, ast_ok = docstring_lines(source)
    sloc_nodoc = sum(1 for i, ln in enumerate(dec_lines, 1)
                     if ln.strip() and i not in doc_lines)

    return (total, non_blank, sloc, sloc_nodoc, count_probes(instrumented_path),
            tokenize_ok, ast_ok)


def read_manifest(manifest: Path, strip_prefix: str, local_dir: Path) -> list[Path]:
    """Resolve a manifest into the local snippet paths it pins (``.py`` files)."""
    paths: list[Path] = []
    for raw in manifest.read_text(encoding="utf-8").splitlines():
        entry = raw.strip()
        if not entry:
            continue
        if not entry.startswith(strip_prefix):
            raise ValueError(f"{manifest.name}: unexpected entry {entry!r}")
        paths.append(local_dir / entry[len(strip_prefix):])
    return paths


def collect(datasets_root: Path, variant: str) -> list[SnippetLoc]:
    """Measure every snippet pinned by the manifests, for one file variant."""
    suffix = ".orig" if variant == "orig" else ""
    rows: list[SnippetLoc] = []
    missing: list[str] = []

    for dataset, manifest_name, prefix, subdir in MANIFESTS:
        manifest = datasets_root / manifest_name
        if not manifest.is_file():
            raise FileNotFoundError(f"manifest not found: {manifest}")

        for py_path in read_manifest(manifest, prefix, datasets_root / subdir):
            path = py_path.with_name(py_path.name + suffix)
            if not path.is_file():
                missing.append(str(path))
                continue
            rel = path.relative_to(datasets_root)
            # open-source paths look like <project>/bodies/<snippet>; SO paths
            # are flat, so the dataset name doubles as the project.
            project = rel.parts[1] if dataset == "open-source" else "so"
            total, non_blank, sloc, sloc_nodoc, probes, tok_ok, ast_ok = \
                measure(path, py_path)
            rows.append(SnippetLoc(
                dataset=dataset,
                project=project,
                snippet=path.name,
                path=str(rel),
                total=total,
                non_blank=non_blank,
                sloc=sloc,
                sloc_nodoc=sloc_nodoc,
                probes=probes,
                tokenize_ok=tok_ok,
                ast_ok=ast_ok,
            ))

    if missing:
        head = "\n".join(f"  {m}" for m in missing[:10])
        more = f"\n  ... and {len(missing) - 10} more" if len(missing) > 10 else ""
        raise FileNotFoundError(
            f"{len(missing)} snippet(s) listed in a manifest are missing "
            f"from disk:\n{head}{more}"
        )
    return rows


def summarize(rows: list[SnippetLoc], metric: str) -> dict:
    """Aggregate LOC statistics over a group of snippets."""
    values = sorted(getattr(r, metric) for r in rows)
    n = len(values)
    return {
        "count": n,
        "total_loc": sum(values),
        "mean_loc": round(statistics.mean(values), 2),
        "median_loc": statistics.median(values),
        "stdev_loc": round(statistics.stdev(values), 2) if n > 1 else 0.0,
        "min_loc": values[0],
        "max_loc": values[-1],
        "p25_loc": values[max(0, (n * 25) // 100 - 1)],
        "p75_loc": values[min(n - 1, (n * 75) // 100)],
    }


def build_report(rows: list[SnippetLoc], metric: str) -> dict:
    """Group the per-snippet rows into per-project / per-dataset / overall stats."""
    report: dict = {"metric": metric, "datasets": {}, "overall": summarize(rows, metric)}
    for dataset, _, _, _ in MANIFESTS:
        ds_rows = [r for r in rows if r.dataset == dataset]
        if not ds_rows:
            continue
        entry = summarize(ds_rows, metric)
        projects = sorted({r.project for r in ds_rows})
        if projects != [dataset]:
            entry["projects"] = {
                p: summarize([r for r in ds_rows if r.project == p], metric)
                for p in projects
            }
        report["datasets"][dataset] = entry
    return report


def format_markdown(reports: dict[str, dict], rows_by_variant: dict[str, list[SnippetLoc]],
                    metric: str) -> str:
    """Render the summary as a markdown document."""
    header = (
        "| Group | # Snippets | Total LOC | Mean LOC | Median | Std | Min | Max |\n"
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |\n"
    )

    def row(label: str, s: dict) -> str:
        return (f"| {label} | {s['count']} | {s['total_loc']} | {s['mean_loc']} | "
                f"{s['median_loc']} | {s['stdev_loc']} | {s['min_loc']} | {s['max_loc']} |\n")

    out = ["# Dataset size and LOC statistics\n",
           f"LOC metric: **{metric}**\n\n"
           "* `total` = all lines\n"
           "* `non_blank` = non-empty lines\n"
           "* `sloc` = non-empty, non-comment lines (docstrings kept)\n"
           "* `sloc_nodoc` = `sloc` minus docstrings -- used in Table 1 of the paper\n"
           "* `probes` = `_l_(` lines in the instrumented file "
           "(coverage probes)\n"]

    for variant, report in reports.items():
        label = "original code (`.py.orig`)" if variant == "orig" \
            else "instrumented code (`.py`, with `_l_()` probes)"
        out.append(f"\n## Variant: {label}\n\n{header}")
        for dataset, stats in report["datasets"].items():
            out.append(row(f"**{dataset}**", stats))
            for project, pstats in stats.get("projects", {}).items():
                out.append(row(f"&nbsp;&nbsp;{project}", pstats))
        out.append(row("**overall**", report["overall"]))

    return "".join(out)


def write_outputs(out_dir: Path, reports: dict[str, dict],
                  rows_by_variant: dict[str, list[SnippetLoc]], markdown: str) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)

    (out_dir / "dataset_loc_summary.json").write_text(
        json.dumps(reports, indent=2), encoding="utf-8")
    (out_dir / "dataset_loc_summary.md").write_text(markdown, encoding="utf-8")

    for variant, rows in rows_by_variant.items():
        csv_path = out_dir / f"dataset_loc_per_snippet_{variant}.csv"
        with csv_path.open("w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(asdict(rows[0]).keys()),
                                    lineterminator="\n")
            writer.writeheader()
            writer.writerows(asdict(r) for r in rows)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Count snippets and LOC for the datasets used in the paper.")
    parser.add_argument("--datasets-root", type=Path, default=DEFAULT_DATASETS_ROOT,
                        help=f"path to the datasets folder (default: {DEFAULT_DATASETS_ROOT})")
    parser.add_argument("--variant", choices=("orig", "instrumented", "both"),
                        default="orig",
                        help="which file variant to measure (default: orig, the "
                             "untouched code -- this is what the paper reports)")
    parser.add_argument("--metric", choices=METRICS, default="sloc_nodoc",
                        help="LOC definition used in the summary tables (default: sloc_nodoc)")
    parser.add_argument("--out-dir", type=Path, default=None,
                        help="write JSON/CSV/markdown here (default: stdout only)")
    args = parser.parse_args(argv)

    root = args.datasets_root.resolve()
    if not root.is_dir():
        parser.error(f"datasets root does not exist: {root}")

    variants = ["orig", "instrumented"] if args.variant == "both" else [args.variant]

    rows_by_variant: dict[str, list[SnippetLoc]] = {}
    reports: dict[str, dict] = {}
    for variant in variants:
        rows = collect(root, variant)
        rows_by_variant[variant] = rows
        reports[variant] = build_report(rows, args.metric)

    markdown = format_markdown(reports, rows_by_variant, args.metric)
    print(markdown)

    if args.out_dir:
        write_outputs(args.out_dir, reports, rows_by_variant, markdown)
        print(f"Wrote JSON/CSV/markdown to {args.out_dir.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
