import argparse
import json
from pathlib import Path
from typing import Any, Literal, overload


CoveragePoint = int | tuple[str, int]
SelectedPrefix = str | tuple[str, str]
SelectedPrefixWithCoverage = tuple[str, float] | tuple[str, str, float]


def _parse_coverage_data(raw: Any) -> list[dict[str, Any]]:
    if isinstance(raw, str):
        raw = raw.strip()
        if not raw:
            return []
        raw = json.loads(raw)
    if isinstance(raw, dict):
        return [raw]
    if isinstance(raw, list):
        return [x for x in raw if isinstance(x, dict)]
    return []


def _extract_covered_elements(
    coverage_data: Any,
    include_file: bool,
) -> set[CoveragePoint]:
    covered: set[CoveragePoint] = set()
    for item in _parse_coverage_data(coverage_data):
        file_path = str(item.get("file", ""))
        for line in item.get("covered_lines", []) or []:
            line_num = int(line)
            covered.add((file_path, line_num) if include_file else line_num)
    return covered


def _extract_best_coverage_percentage(coverage_data: Any) -> float:
    best = 0.0
    for item in _parse_coverage_data(coverage_data):
        coverage_percentage = item.get("coverage_percentage")
        if coverage_percentage is None:
            continue
        best = max(best, float(coverage_percentage))
    return best


def _reduce_bitsets(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    bit_to_entry: dict[int, dict[str, Any]] = {}
    for entry in entries:
        bits = entry["bits"]
        if bits == 0:
            continue
        if bits not in bit_to_entry:
            bit_to_entry[bits] = entry

    reduced = list(bit_to_entry.values())
    kept: list[dict[str, Any]] = []

    for i, entry in enumerate(reduced):
        bits_i = entry["bits"]
        dominated = False
        for j, other in enumerate(reduced):
            if i == j:
                continue
            bits_j = other["bits"]
            if bits_i != bits_j and (bits_i | bits_j) == bits_j:
                dominated = True
                break
        if not dominated:
            kept.append(entry)

    return kept


def _find_best_cover_with_limit(
    entries: list[dict[str, Any]],
    n: int,
    max_states: int,
) -> list[dict[str, Any]]:
    if not entries:
        return []
    if n <= 0:
        return []

    entries = sorted(
        entries,
        key=lambda x: (x["bits"].bit_count(), -x["original_index"]),
        reverse=True,
    )

    parents: list[dict[int, tuple[int, int]]] = [{0: (-1, -1)}] + [dict() for _ in range(n)]
    total_states = 1

    for idx, entry in enumerate(entries):
        bits = entry["bits"]
        for size in range(n, 0, -1):
            prev_states = list(parents[size - 1].keys())
            current_states = parents[size]
            for state in prev_states:
                nxt = state | bits
                if nxt == state or nxt in current_states:
                    continue
                current_states[nxt] = (state, idx)
                total_states += 1
                if total_states > max_states:
                    raise RuntimeError(
                        f"state space exceeded max_states={max_states}; increase this limit"
                    )

    best_state = 0
    best_size = 0
    for size in range(1, n + 1):
        for state in parents[size]:
            state_score = state.bit_count()
            best_score = best_state.bit_count()
            if state_score > best_score or (state_score == best_score and size < best_size):
                best_state = state
                best_size = size

    if best_state == 0:
        return []

    chosen_indices: list[int] = []
    cur_state = best_state
    cur_size = best_size
    while cur_size > 0:
        prev_state, idx = parents[cur_size][cur_state]
        chosen_indices.append(idx)
        cur_state = prev_state
        cur_size -= 1
    chosen_indices.reverse()

    selected = [entries[i] for i in chosen_indices]
    return sorted(selected, key=lambda x: x["original_index"])


def _select_entries(
    jsonl_path: str,
    n: int = 1,
    max_states: int = 2_000_000,
    include_file: bool = False,
) -> list[dict[str, Any]]:
    parsed: list[dict[str, Any]] = []
    all_elements: set[CoveragePoint] = set()

    with open(jsonl_path, "r", encoding="utf-8") as f:
        for i, line in enumerate(f):
            line = line.strip()
            if not line:
                continue

            obj = json.loads(line)
            covered = _extract_covered_elements(
                obj.get("coverage_data"),
                include_file=include_file,
            )

            parsed.append(
                {
                    "original_index": i,
                    "prefix": obj.get("prefix", ""),
                    "suffix": obj.get("suffix") or "",
                    "covered": covered,
                    "coverage_percentage": _extract_best_coverage_percentage(obj.get("coverage_data")),
                }
            )
            all_elements |= covered

    if not parsed:
        return []

    element_to_bit = {
        elem: idx for idx, elem in enumerate(sorted(all_elements, key=str))
    }
    for entry in parsed:
        bits = 0
        for elem in entry["covered"]:
            bits |= 1 << element_to_bit[elem]
        entry["bits"] = bits

    reduced = _reduce_bitsets(parsed)
    return _find_best_cover_with_limit(reduced, n=n, max_states=max_states)


def _format_selected_entries(
    entries: list[dict[str, Any]],
    is_suffix: bool,
) -> list[SelectedPrefix]:
    if is_suffix:
        return [
            (str(entry["prefix"]), str(entry.get("suffix", "")))
            for entry in entries
        ]
    return [str(entry["prefix"]) for entry in entries]


def _format_selected_entries_with_coverage(
    entries: list[dict[str, Any]],
    is_suffix: bool,
) -> list[SelectedPrefixWithCoverage]:
    if is_suffix:
        return [
            (
                str(entry["prefix"]),
                str(entry.get("suffix", "")),
                float(entry.get("coverage_percentage", 0.0)),
            )
            for entry in entries
        ]
    return [
        (str(entry["prefix"]), float(entry.get("coverage_percentage", 0.0)))
        for entry in entries
    ]


@overload
def solve(
    jsonl_path: str,
    n: int = 1,
    max_states: int = 2_000_000,
    include_file: bool = False,
    is_suffix: Literal[False] = False,
) -> list[str]: ...


@overload
def solve(
    jsonl_path: str,
    n: int = 1,
    max_states: int = 2_000_000,
    include_file: bool = False,
    is_suffix: Literal[True] = True,
) -> list[tuple[str, str]]: ...


def solve(
    jsonl_path: str,
    n: int = 1,
    max_states: int = 2_000_000,
    include_file: bool = False,
    is_suffix: bool = False,
) -> list[SelectedPrefix]:
    selected = _select_entries(
        jsonl_path,
        n=n,
        max_states=max_states,
        include_file=include_file,
    )
    return _format_selected_entries(selected, is_suffix=is_suffix)


@overload
def solve_from_folder(
    folder_path: str,
    result_filename: str = "saved_results.jsonl",
    n: int = 1,
    max_states: int = 2_000_000,
    include_file: bool = False,
    is_suffix: Literal[False] = False,
) -> list[str]: ...


@overload
def solve_from_folder(
    folder_path: str,
    result_filename: str = "saved_results.jsonl",
    n: int = 1,
    max_states: int = 2_000_000,
    include_file: bool = False,
    is_suffix: Literal[True] = True,
) -> list[tuple[str, str]]: ...


def solve_from_folder(
    folder_path: str,
    result_filename: str = "saved_results.jsonl",
    n: int = 1,
    max_states: int = 2_000_000,
    include_file: bool = False,
    is_suffix: bool = False,
) -> list[SelectedPrefix]:
    jsonl_path = Path(folder_path) / result_filename
    if not jsonl_path.is_file():
        raise FileNotFoundError(f"saved results file not found: {jsonl_path}")

    return solve(
        str(jsonl_path),
        n=n,
        max_states=max_states,
        include_file=include_file,
        is_suffix=is_suffix,
    )


@overload
def find_cov_set_from_folder(
    folder_path: str,
    result_filename: str = "saved_results.jsonl",
    n: int = 1,
    max_states: int = 2_000_000,
    include_file: bool = False,
    is_suffix: Literal[False] = False,
) -> list[str]: ...


@overload
def find_cov_set_from_folder(
    folder_path: str,
    result_filename: str = "saved_results.jsonl",
    n: int = 1,
    max_states: int = 2_000_000,
    include_file: bool = False,
    is_suffix: Literal[True] = True,
) -> list[tuple[str, str]]: ...


def find_cov_set_from_folder(
    folder_path: str,
    result_filename: str = "saved_results.jsonl",
    n: int = 1,
    max_states: int = 2_000_000,
    include_file: bool = False,
    is_suffix: bool = False,
) -> list[SelectedPrefix]:
    return solve_from_folder(
        folder_path=folder_path,
        result_filename=result_filename,
        n=n,
        max_states=max_states,
        include_file=include_file,
        is_suffix=is_suffix,
    )


@overload
def find_cov_set_with_coverage_from_folder(
    folder_path: str,
    result_filename: str = "saved_results.jsonl",
    n: int = 1,
    max_states: int = 2_000_000,
    include_file: bool = False,
    is_suffix: Literal[False] = False,
) -> list[tuple[str, int]]: ...


@overload
def find_cov_set_with_coverage_from_folder(
    folder_path: str,
    result_filename: str = "saved_results.jsonl",
    n: int = 1,
    max_states: int = 2_000_000,
    include_file: bool = False,
    is_suffix: Literal[True] = True,
) -> list[tuple[str, str, int]]: ...


def find_cov_set_with_coverage_from_folder(
    folder_path: str,
    result_filename: str = "saved_results.jsonl",
    n: int = 1,
    max_states: int = 2_000_000,
    include_file: bool = False,
    is_suffix: bool = False,
) -> list[SelectedPrefixWithCoverage]:
    selected = _select_entries(
        str(Path(folder_path) / result_filename),
        n=n,
        max_states=max_states,
        include_file=include_file,
    )
    return _format_selected_entries_with_coverage(selected, is_suffix=is_suffix)


def _union_coverage_count(entries: list[dict[str, Any]]) -> int:
    union_coverage: set[CoveragePoint] = set()
    for entry in entries:
        union_coverage |= entry["covered"]
    return len(union_coverage)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Find up to n prefixes that maximize union coverage from saved_results.jsonl"
    )
    parser.add_argument(
        "input_path",
        help="Path to saved_results.jsonl or a folder containing it",
    )
    parser.add_argument(
        "-n",
        "--max-prefixes",
        type=int,
        default=1,
        help="Maximum number of prefixes allowed in the returned set (default: 1)",
    )
    parser.add_argument(
        "--max-states",
        type=int,
        default=2_000_000,
        help="DP state cap for exact search (default: 2000000)",
    )
    parser.add_argument(
        "--include-file",
        action="store_true",
        help="Treat coverage points as (file, line) instead of line only",
    )
    parser.add_argument(
        "--result-filename",
        default="saved_results.jsonl",
        help="Filename to load when input_path is a folder",
    )
    args = parser.parse_args()

    input_path = Path(args.input_path)
    if input_path.is_dir():
        selected_entries = _select_entries(
            str(input_path / args.result_filename),
            n=args.max_prefixes,
            max_states=args.max_states,
            include_file=args.include_file,
        )
        result = [str(entry["prefix"]) for entry in selected_entries]
    else:
        selected_entries = _select_entries(
            str(input_path),
            n=args.max_prefixes,
            max_states=args.max_states,
            include_file=args.include_file,
        )
        result = [str(entry["prefix"]) for entry in selected_entries]

    summary = {
        "selected_prefix_count": len(result),
        "union_coverage_count": _union_coverage_count(selected_entries),
        "input_path": str(input_path),
    }
    print(summary)


if __name__ == "__main__":
    main()
