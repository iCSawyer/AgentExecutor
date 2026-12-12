"""Detect snippets that still need suffix-side execution in the RLExecutor workflow.

The project executes ``new_code.py`` as ``prefix + old_code + suffix`` and
measures line coverage on the instrumented old code by counting eager
``l3.Runtime._l_(...)`` probes.  This module answers the practical question for
the "prefix-only" case:

Return ``True`` iff executing ``prefix + old_code`` would not trigger any eager
coverage probes from the old code itself.

When available, the decision is made from the sibling instrumented file
(``.py`` next to ``.py.orig``), because that exactly matches how coverage is
computed.  When no instrumented file is available, the function falls back to a
conservative syntax-only approximation that mirrors the line-coverage
instrumenter: only a module docstring and top-level function definitions are
treated as eager-coverage-free.

Returns ``False`` whenever the result cannot be determined reliably, including
on I/O errors, empty files, and syntax errors in the file that should drive the
decision.
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Optional, Union


def _is_module_docstring(statement: ast.stmt, index: int) -> bool:
    if index != 0 or not isinstance(statement, ast.Expr):
        return False

    value = statement.value
    return isinstance(value, ast.Constant) and isinstance(value.value, str)


def _has_no_eager_coverage_fallback_ast(source: str) -> bool:
    tree = ast.parse(source)
    for index, statement in enumerate(tree.body):
        if _is_module_docstring(statement, index):
            continue

        if isinstance(statement, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue

        return False

    return True


class _EagerProbeDetector(ast.NodeVisitor):
    """Find eager ``_l_(...)`` probes in instrumented code."""

    def __init__(self) -> None:
        self.function_depth = 0
        self.lambda_depth = 0
        self.found_eager_probe = False

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self.function_depth += 1
        self.generic_visit(node)
        self.function_depth -= 1

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self.function_depth += 1
        self.generic_visit(node)
        self.function_depth -= 1

    def visit_Lambda(self, node: ast.Lambda) -> None:
        self.lambda_depth += 1
        self.generic_visit(node)
        self.lambda_depth -= 1

    def visit_Call(self, node: ast.Call) -> None:
        if self.found_eager_probe:
            return

        if (
            isinstance(node.func, ast.Name)
            and node.func.id == "_l_"
            and self.function_depth == 0
            and self.lambda_depth == 0
        ):
            self.found_eager_probe = True
            return

        self.generic_visit(node)


def _has_no_eager_coverage_instrumented_ast(source: str) -> bool:
    tree = ast.parse(source)
    detector = _EagerProbeDetector()
    detector.visit(tree)
    return not detector.found_eager_probe


def _resolve_instrumented_path(filepath: Path) -> Optional[Path]:
    if filepath.name.endswith(".py.orig"):
        sibling = filepath.with_suffix("")
        if sibling.exists():
            return sibling
        return None

    if filepath.suffix == ".py":
        return filepath

    return None


def has_prefix_only_deferred_old_code(filepath: Union[str, Path]) -> bool:
    """Return ``True`` iff prefix-only execution yields no eager old-code coverage."""

    path = Path(filepath)
    instrumented_path = _resolve_instrumented_path(path)

    if instrumented_path is not None:
        try:
            source = instrumented_path.read_text(encoding="utf-8", errors="replace")
        except Exception:
            return False

        if not source.strip():
            return False

        try:
            return _has_no_eager_coverage_instrumented_ast(source)
        except SyntaxError:
            return False
        except Exception:
            return False

    try:
        source = path.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return False

    if not source.strip():
        return False

    try:
        return _has_no_eager_coverage_fallback_ast(source)
    except SyntaxError:
        return False
    except Exception:
        return False


def has_def_no_toplevel_call(filepath: Union[str, Path]) -> bool:
    """Backward-compatible alias for the stricter prefix-only deferred check."""

    return has_prefix_only_deferred_old_code(filepath)


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python aux_utils.py <file> [file ...]")
        sys.exit(0)

    for path in sys.argv[1:]:
        result = has_prefix_only_deferred_old_code(path)
        flag = "YES" if result else "no"
        print(f"[{flag}]  {path}")
