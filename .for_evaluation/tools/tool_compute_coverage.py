#!/usr/bin/env python
"""
WARNING FOR AGENT: YOU SHOULD NEVER EVER EDIT THIS FILE.
version: without suffix
"""

import subprocess
import sys
import json
import os
import difflib
from l3.Util import get_undefined_variables_and_attributes
import tempfile

ORI_CODE_PATH = "/workspace/Evaluation/main_directory/tools/.metadata/ori_code.py"
INSTRUMENTED_CODE_PATH = "/workspace/Evaluation/main_directory/tools/.metadata/instrumented_code.py"
EVALUATION_DIRECTORY = "/workspace/Evaluation/main_directory"
BATCH_COVERAGE_TIMEOUT_SECONDS = 120
NUM_WORKERS = 16


class CoverageToolFeedback(Exception):
    pass


def _load_existing_batch_summary(batch_output_path: str):
    if not os.path.exists(batch_output_path):
        return {}
    try:
        with open(batch_output_path, "r", encoding="utf-8") as f:
            summary = json.load(f)
    except Exception:
        return {}
    return summary if isinstance(summary, dict) else {}


def _load_existing_batch_results(batch_output_path: str):
    summary = _load_existing_batch_summary(batch_output_path)
    results = summary.get("results", [])
    return [entry for entry in results if isinstance(entry, dict)] if isinstance(results, list) else []


def _merge_batch_results(existing_results, new_results):
    merged = {}
    for entry in existing_results:
        key = entry.get("filepath") or entry.get("filename")
        if key is not None:
            merged[str(key)] = entry
    for entry in new_results:
        key = entry.get("filepath") or entry.get("filename")
        if key is not None:
            merged[str(key)] = entry
    return list(merged.values())


def _read_generator_program(folder_path: str, batch_output_path: str):
    generator_path = os.path.join(os.path.dirname(folder_path), "generator.py")
    if os.path.exists(generator_path):
        try:
            with open(generator_path, "r", encoding="utf-8") as f:
                return f.read()
        except Exception:
            pass
    return _load_existing_batch_summary(batch_output_path).get("generator_program")


def _build_batch_summary(folder_path: str, batch_output_path: str, results):
    best_entry = None
    best_coverage = -1.0
    for entry in results:
        cov = entry.get("cov")
        if not isinstance(cov, (int, float)) or float(cov) <= best_coverage:
            continue
        best_coverage = float(cov)
        best_entry = {
            "filename": entry.get("filename"),
            "filepath": entry.get("filepath"),
            "cov": entry.get("cov"),
            "prefix": entry.get("prefix", ""),
            "suffix": entry.get("suffix", ""),
        }

    return {
        "best_coverage": best_coverage if best_coverage >= 0 else "NONE",
        "best_entry": best_entry,
        "folder_path": folder_path,
        "file_count": len(results),
        "generator_program": _read_generator_program(folder_path, batch_output_path),
        "results": results,
    }


def compute_coverage_batch(folder_path: str):
    folder_path = os.path.abspath(folder_path)
    batch_output_path = os.path.join(folder_path, "batch_coverage_summary.json")
    if not os.path.isdir(folder_path):
        print(f"Batch folder does not exist: {folder_path}")
        print("Best coverage: NONE")
        return

    code_files = sorted(
        os.path.join(folder_path, name)
        for name in os.listdir(folder_path)
        if name.endswith(".py") and os.path.isfile(os.path.join(folder_path, name))
    )

    total_files = len(code_files)
    if total_files == 0:
        summary = _build_batch_summary(
            folder_path,
            batch_output_path,
            _load_existing_batch_results(batch_output_path),
        )
        with open(batch_output_path, "w", encoding="utf-8") as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)
        print(f"Batch coverage summary saved to: {batch_output_path}")
        if summary["best_entry"] is not None:
            print(f"Best coverage: {summary['best_entry']['cov']} ({summary['best_entry']['filename']})")
        else:
            print("Best coverage: NONE")
        return

    concurrent_futures = __import__("concurrent.futures", fromlist=["ThreadPoolExecutor", "as_completed"])
    default_max_workers = NUM_WORKERS
    max_workers = min(default_max_workers, total_files, max(1, os.cpu_count() or 1))
    print(f"Using {max_workers} threads for batch coverage computation.")
    ori_code = open(ORI_CODE_PATH, "r", encoding="utf-8").read()
    instrumented_code = open(INSTRUMENTED_CODE_PATH, "r", encoding="utf-8").read()
    tools_dir = os.path.join(EVALUATION_DIRECTORY, "tools")

    def evaluate_one(index_and_path):
        index, code_file = index_and_path
        entry = {
            "filename": os.path.basename(code_file),
            "filepath": code_file,
            "status": "unknown",
            "cov": "NONE",
        }
        coverage_instrumented_code_path = None
        coverage_json_path = None

        try:
            new_code = open(code_file, "r", encoding="utf-8").read()
            idx = new_code.find(ori_code)
            if idx == -1:
                if new_code.find(ori_code.strip()) != -1:
                    raise CoverageToolFeedback("Old code is found in new code but with changed format.")
                raise CoverageToolFeedback("`old_code.py` is not found in `new_code.py`.")
            if new_code.find(ori_code, idx + 1) != -1:
                raise CoverageToolFeedback("Old code occurs multiple times.")

            prefix = new_code[:idx]
            suffix = new_code[idx + len(ori_code) :]
            entry["prefix"] = prefix
            entry["suffix"] = suffix
            coverage_prefix = process_prefix_or_suffix(prefix)
            coverage_suffix = process_prefix_or_suffix(suffix)
            coverage_instrumented_code = coverage_prefix + instrumented_code + coverage_suffix

            tmp_file = tempfile.NamedTemporaryFile(
                "w",
                suffix=".py",
                dir=tools_dir,
                delete=False,
            )
            try:
                coverage_instrumented_code_path = tmp_file.name
                tmp_file.write(coverage_instrumented_code)
                tmp_file.flush()
            finally:
                tmp_file.close()

            base, _ = os.path.splitext(coverage_instrumented_code_path)
            coverage_json_path = base + "_coverage.json"
            try:
                result = subprocess.run(
                    [
                        os.path.join(EVALUATION_DIRECTORY, "venv/bin/python"),
                        coverage_instrumented_code_path,
                        "coverage_tool",
                        coverage_json_path,
                        "json",
                    ],
                    check=False,
                    capture_output=True,
                    text=True,
                    timeout=BATCH_COVERAGE_TIMEOUT_SECONDS,
                )
            except subprocess.TimeoutExpired:
                entry["status"] = "timeout"
                entry["cov"] = "TIMEOUT"
                entry["message"] = f"Coverage computation timed out after {BATCH_COVERAGE_TIMEOUT_SECONDS} seconds."
                return index, entry
            coverage_out = ""
            if result.stdout:
                coverage_out += result.stdout
            if result.stderr:
                coverage_out += result.stderr
            if coverage_out.strip() and result.returncode != 0:
                entry["output"] = coverage_out
            entry["return_code"] = result.returncode

            if os.path.exists(coverage_json_path):
                with open(coverage_json_path, "r", encoding="utf-8") as f:
                    coverage_data = json.load(f)
                entry["coverage_data"] = coverage_data
                if coverage_data:
                    coverage_item = coverage_data[0]
                    entry["cov"] = coverage_item.get("coverage_percentage", "NONE")
                    entry["covered_lines"] = coverage_item.get("covered_lines")
                    entry["num_covered_lines"] = coverage_item.get("num_covered_lines")
                    entry["total_lines"] = coverage_item.get("total_lines")
                entry["status"] = "success"
            else:
                entry["status"] = "error" if result.returncode != 0 else "success"
                entry["cov"] = "ERROR" if result.returncode != 0 else "NONE"
        except CoverageToolFeedback as exc:
            entry["status"] = "feedback"
            entry["cov"] = "ERROR"
            entry["message"] = str(exc)
        except Exception as exc:
            entry["status"] = "error"
            entry["cov"] = "ERROR"
            entry["message"] = str(exc)
        finally:
            if coverage_instrumented_code_path and os.path.exists(coverage_instrumented_code_path):
                os.remove(coverage_instrumented_code_path)
            if coverage_json_path and os.path.exists(coverage_json_path):
                os.remove(coverage_json_path)

        return index, entry

    results = [None] * total_files
    best_entry = None
    best_coverage = -1.0

    completed = 0
    with concurrent_futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_code_file = {
            executor.submit(evaluate_one, (index, code_file)): code_file for index, code_file in enumerate(code_files)
        }
        for future in concurrent_futures.as_completed(future_to_code_file):
            code_file = future_to_code_file[future]
            try:
                index, entry = future.result()
            except Exception as exc:
                index = code_files.index(code_file)
                entry = {
                    "filename": os.path.basename(code_file),
                    "filepath": code_file,
                    "status": "error",
                    "cov": "ERROR",
                    "message": str(exc),
                }
            results[index] = entry
            completed += 1
            bar_width = 30
            filled = int(bar_width * completed / total_files)
            bar = "#" * filled + "-" * (bar_width - filled)
            print(
                f"\rBatch progress: [{bar}] {completed}/{total_files}",
                end="",
                flush=True,
            )

            if isinstance(entry.get("cov"), (int, float)) and entry["cov"] > best_coverage:
                best_coverage = float(entry["cov"])
                best_entry = {
                    "filename": entry["filename"],
                    "filepath": entry["filepath"],
                    "cov": entry["cov"],
                }

    print()

    merged_results = _merge_batch_results(
        _load_existing_batch_results(batch_output_path),
        [entry for entry in results if entry is not None],
    )
    summary = _build_batch_summary(folder_path, batch_output_path, merged_results)

    with open(batch_output_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print(f"Batch coverage summary saved to: {batch_output_path}")
    if summary["best_entry"] is not None:
        print(f"Best coverage: {summary['best_entry']['cov']} ({summary['best_entry']['filename']})")
    else:
        print("Best coverage: NONE")


def process_prefix_or_suffix(prediction: str):
    if prediction is None:
        return ""

    text = prediction.replace("\r\n", "\n").replace("\r", "\n")
    if text.strip() == "":
        return ""

    out = []
    for line in text.splitlines(keepends=True):
        has_newline = line.endswith("\n")
        content = line[:-1] if has_newline else line

        if "# pragma: no cover" in content:
            out.append(line)
        elif content.strip() == "":
            out.append(line)
        else:
            suffix = "\n" if has_newline else ""
            # out.append(f"{content} # pragma: no cover{suffix}")
            out.append(f"{content}{suffix}")

    return "".join(out)


def add_comment_to_uncovered_lines(covered_lines, reverse=False):
    """
    modified from Util.py in l3.
    """
    # assert not reverse, (
    #     "reverse=True is not supported; the reverse logic was previously dead code and has been removed."
    # )

    instrumented_code = open(INSTRUMENTED_CODE_PATH, "r", encoding="utf-8").read()
    code = instrumented_code.split("\n")
    updated_code = []

    triple_quotes = 0

    for line_index in range(len(code) - 1):
        if code[line_index].strip() != "" and code[line_index] != "# L3: DO NOT INSTRUMENT":
            if (
                not code[line_index].strip().startswith('"""')
                and code[line_index].strip()[0] != "#"
                and not triple_quotes % 2
            ):
                if "_l_" not in code[line_index]:
                    covered_line = False
                    for iid in covered_lines:
                        if f"_l_({iid})" in code[line_index + 1]:
                            updated_code.append(code[line_index])
                            covered_line = True
                            break
                    if not covered_line:
                        updated_code.append(f"{code[line_index]} # [UNCOVERED]")
            else:
                updated_code.append(code[line_index])
                if code[line_index].strip().startswith('"""'):
                    triple_quotes += 1
                if len(code[line_index].strip()) > 3 and code[line_index].strip().endswith('"""'):
                    triple_quotes += 1

    if "_l_" not in code[-1]:
        updated_code.append(code[-1])

    result_code = "\n".join(updated_code)

    if reverse:
        marker = "# [UNCOVERED]"
        result_code_lines = []
        for line in result_code.splitlines(keepends=True):
            content = line.rstrip("\r\n")
            newline = line[len(content) :]
            trimmed = content.rstrip()

            if trimmed.endswith(marker):
                new_content = trimmed[: -len(marker)].rstrip()
            else:
                new_content = content + f" {marker}"
            result_code_lines.append(new_content + newline)
        result_code = "".join(result_code_lines)

    # Keep all lines of the illustrative code.
    result_code = "\n".join(updated_code)
    # result_code = "\n".join(updated_code[1:])
    return result_code


def compute_coverage(new_code_path: str):
    ori_code = open(ORI_CODE_PATH, "r", encoding="utf-8").read()
    new_code = open(new_code_path, "r", encoding="utf-8").read()

    def _get_diff():
        _diff = difflib.unified_diff(
            ori_code.splitlines(keepends=True),
            new_code.splitlines(keepends=True),
            fromfile="old_code.py",
            tofile="new_code.py",
        )
        return "".join(_diff)

    #########################################################
    # get undefined variables for **old code**
    #########################################################
    undefined_variables, undefined_attributes = get_undefined_variables_and_attributes(new_code)
    undefined_elements = set(undefined_variables + undefined_attributes)    
    possible_undefined_elements = set()
    for var in undefined_elements:
        _l_vars = [
            f"{var} =",
            f"class {var}",
            f"def {var}",
            f"import {var}",
            f"from {var} import",
        ]
        if any(f"{_l_var}" in new_code for _l_var in _l_vars):
            continue
        possible_undefined_elements.add(var)

    #########################################################
    # 1. check if new code contains old code
    #########################################################
    idx = new_code.find(ori_code)
    if idx == -1:
        # 1.1 found but with changed format
        if new_code.find(ori_code.strip()) != -1:
            raise CoverageToolFeedback(
                """
Do not include incomplete code (`old_code.py`) in `new_code.py`, even if it is with changed format like indentation, comment, whitespace, or wrapped in blocks. Incomplete code included in this way does not count for coverage computation.
Please strictly use the recommended command to add the prefix:
```bash
{
    cat << 'PREFIX'
# prefix code here
PREFIX
    cat old_code.py
} > new_code.py
```
"""
            )
        # 1.2 actually not found
        raise CoverageToolFeedback(
            """
Incomplete code (`old_code.py`) is not found in `new_code.py`.
Please strictly use the recommended command to add the prefix:
```bash
{
    cat << 'PREFIX'
# prefix code here
PREFIX
    cat old_code.py
} > new_code.py
```
"""
        )
    # 1.3 occurs multiple times
    elif idx != -1 and new_code.find(ori_code, idx + 1) != -1:
        raise CoverageToolFeedback(
            '''
Incomplete code (`old_code.py`) occurs multiple times in `new_code.py`.
Please strictly use the recommended command to add the prefix:
```bash
{
    cat << 'PREFIX'
# prefix code here
PREFIX
    cat old_code.py
} > new_code.py
```

If you want to call the incomplete code multiple times, you can add the suffix to use string interpolation:
```python
code = """\
# ===== BEGIN OF CODE =====
if x == 1: 
    print("x is 1")
else:
    print("x is not 1")
# ===== END OF CODE =====
"""
x = 1 # define variables here
exec(code) # call the code block
x = 2 # define variables here
exec(code) # call the code block multiple times
```
Use the following command to add the prefix and suffix in the meantime:
```bash
{
    cat << 'PREFIX'
# prefix code here
PREFIX
    cat old_code.py
    cat << 'SUFFIX'
# suffix code here
SUFFIX
} > new_code.py
```
'''
        )
    else:
        prefix = new_code[:idx]
        suffix = new_code[idx + len(ori_code) :]
        assert prefix + ori_code + suffix == new_code

    #########################################################
    # 2. Add prefix and suffix to instrumented code
    #########################################################
    coverage_prefix = process_prefix_or_suffix(prefix)
    coverage_suffix = process_prefix_or_suffix(suffix)
    instrumented_code = open(INSTRUMENTED_CODE_PATH, "r", encoding="utf-8").read()
    coverage_instrumented_code = coverage_prefix + instrumented_code + coverage_suffix

    #########################################################
    # 3. Create coverage instrumented code file
    #########################################################
    coverage_instrumented_code_dir = os.path.join(EVALUATION_DIRECTORY, "tools")
    tmp_file = tempfile.NamedTemporaryFile("w", suffix=".py", dir=coverage_instrumented_code_dir, delete=False)
    try:
        coverage_instrumented_code_path = tmp_file.name
        tmp_file.write(coverage_instrumented_code)
        tmp_file.flush()
    finally:
        tmp_file.close()
    base, _ = os.path.splitext(coverage_instrumented_code_path)
    coverage_json_path = base + "_coverage.json"

    #########################################################
    # 4. Run coverage.py
    #########################################################
    coverage_out = ""
    result = subprocess.run(
        [
            os.path.join(EVALUATION_DIRECTORY, "venv/bin/python"),
            coverage_instrumented_code_path,
            "coverage_tool",
            coverage_json_path,
            "json",
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    if result.stdout != "":
        coverage_out += result.stdout
    if result.stderr != "":
        coverage_out += result.stderr
    return_code = result.returncode

    #########################################################
    # 5. Check coverage result
    #########################################################
    if os.path.exists(coverage_json_path):
        with open(coverage_json_path, "r", encoding="utf-8") as f:
            coverage_data = json.load(f)

        # save all results to saved_results.jsonl
        covered_lines = coverage_data[0]["covered_lines"]
        illustrative_coverage_code = add_comment_to_uncovered_lines(covered_lines)
        illustrative_coverage_code = prefix + illustrative_coverage_code + suffix
        reversed_illustrative_coverage_code = add_comment_to_uncovered_lines(covered_lines, reverse=True)
        reversed_illustrative_coverage_code = prefix + reversed_illustrative_coverage_code + suffix

        with open(
            os.path.join(EVALUATION_DIRECTORY, "tools", ".metadata", ".env"),
            "r",
            encoding="utf-8",
        ) as f:
            env = f.read()
        single_output_dir = env.split("SINGLE_OUTPUT_DIR=")[1].strip()
        save_file = os.path.join(single_output_dir, "saved_results.jsonl")

        with open(save_file, "a", encoding="utf-8") as f:
            json.dump(
                {
                    "coverage_data": json.dumps(coverage_data, ensure_ascii=False),
                    "prefix": prefix,
                    "suffix": suffix,
                    "coverage_instrumented_code": coverage_instrumented_code,
                    "illustrative_coverage_code": illustrative_coverage_code,
                    "reversed_illustrative_coverage_code": reversed_illustrative_coverage_code,
                },
                f,
                ensure_ascii=False,
            )
            f.write("\n")

        # check coverage result
        if coverage_data[0]["coverage_percentage"] >= 1.0:
            print("The coverage is 1.0. Please stop and submit.")
        else:
            
            if coverage_data[0]["coverage_percentage"] <= 0.0:
                msg = """
The coverage is 0.0, which means the incomplete code part is not covered at all. 

Please note that the prefix is executed before the incomplete code, and **only the coverage of the incomplete code is considered**. That is, after adding a prefix to the incomplete code, we do not consider the coverage of the prefix. 
"""
            else:
                msg = f"""
The coverage is {coverage_data[0]["coverage_percentage"]}. Please refine the prefix to cover more lines.

### Coverage Details
Here is the coverage details where `# [UNCOVERED]` marks uncovered lines:
```python
{illustrative_coverage_code.strip()}
```
"""             
            if len(possible_undefined_elements) > 0:
                msg += f"""
## Potential Undefined Elements
These elements may not be defined in the prefix:
{", ".join(possible_undefined_elements)}
Note that the result may be inaccurate. Ignore this if it is not a problem.
"""

            if return_code != 0:
                msg += f"""
### Return Code and Output
- Return code: {return_code}
- Output: {coverage_out}
"""

            msg += """
### Hints
- Use objects defined in the incomplete code: try to use `atexit` function.
- Require common libraries: import them in the prefix; install them with `uv pip install --python venv/bin/python ...`.
- Fail to use real libraries, files, APIs, etc.: mock them in the prefix. 

Based on the above information, please find uncovered lines, reason about the failure reason, and refine the prefix.
"""
            raise CoverageToolFeedback(msg)
    else:
        msg = f"""
No coverage is computed because the following error: 
### Return code: {return_code}

### Output: 
{coverage_out}

Based on the above information, please reason about the failure reason, and refine the prefix.
"""
        if coverage_out.strip() == "":
            msg += """
There is no output. Please check if the code is executed successfully. 
You can check issues like `exit()` and exception handling. Try to solve them.
"""
        raise CoverageToolFeedback(msg)


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "batch":
        compute_coverage_batch(sys.argv[2])
    else:
        modified_code_path = sys.argv[1]
        compute_coverage(modified_code_path)
