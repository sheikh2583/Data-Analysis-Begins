from __future__ import annotations

import argparse
import json
import sys
import traceback
import uuid
from dataclasses import dataclass
from pathlib import Path

import nbformat
from nbclient import NotebookClient


@dataclass
class ExecutionFailure:
    path: Path
    message: str


@dataclass
class IdIssue:
    path: Path
    cell_number: int
    issue_type: str


def discover_notebooks(root: Path) -> list[Path]:
    return sorted(root.glob("Models/**/*.ipynb"))


def find_project_root(start: Path) -> Path | None:
    current = start.resolve()
    for candidate in [current, *current.parents]:
        if (candidate / "Models").is_dir():
            return candidate
    return None


def audit_ids_raw(notebooks: list[Path]) -> list[IdIssue]:
    issues: list[IdIssue] = []

    for notebook_path in notebooks:
        data = json.loads(notebook_path.read_text(encoding="utf-8"))
        cells = data.get("cells", [])

        ids: list[str | None] = []
        for idx, cell in enumerate(cells, start=1):
            cell_id = cell.get("id", None)
            if not isinstance(cell_id, str) or not cell_id.strip():
                issues.append(IdIssue(notebook_path, idx, "missing"))
                ids.append(None)
            else:
                ids.append(cell_id)

        seen: set[str] = set()
        for idx, cell_id in enumerate(ids, start=1):
            if cell_id is None:
                continue
            if cell_id in seen:
                issues.append(IdIssue(notebook_path, idx, "duplicate"))
            else:
                seen.add(cell_id)

    return issues


def fix_ids(notebooks: list[Path]) -> list[Path]:
    changed: list[Path] = []

    for notebook_path in notebooks:
        notebook = nbformat.read(notebook_path, as_version=4)
        seen: set[str] = set()
        dirty = False

        for cell in notebook.cells:
            cell_id = cell.get("id")
            if not isinstance(cell_id, str) or not cell_id.strip() or cell_id in seen:
                new_id = uuid.uuid4().hex[:8]
                while new_id in seen:
                    new_id = uuid.uuid4().hex[:8]
                cell["id"] = new_id
                cell_id = new_id
                dirty = True
            seen.add(cell_id)

        if dirty:
            nbformat.write(notebook, notebook_path)
            changed.append(notebook_path)

    return changed


def execute_notebooks(notebooks: list[Path], timeout: int) -> list[ExecutionFailure]:
    failures: list[ExecutionFailure] = []

    for notebook_path in notebooks:
        print(f"RUN {notebook_path.as_posix()}")
        try:
            notebook = nbformat.read(notebook_path, as_version=4)
            client = NotebookClient(
                notebook,
                timeout=timeout,
                kernel_name="python3",
                allow_errors=False,
            )
            client.execute()
            print("  OK")
        except Exception as exc:
            message = "".join(traceback.format_exception_only(type(exc), exc)).strip()
            print(f"  FAIL: {message}")
            failures.append(ExecutionFailure(notebook_path, message))

    return failures


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Audit/fix notebook cell IDs and optionally execute all notebooks."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=None,
        help="Project root containing Models/. If omitted, auto-detected.",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=300,
        help="Execution timeout per cell in seconds.",
    )
    parser.add_argument(
        "--no-run",
        action="store_true",
        help="Only audit/fix IDs and skip notebook execution.",
    )
    parser.add_argument(
        "--fix-cell-ids",
        action="store_true",
        help="Automatically fix missing/duplicate cell IDs.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.root is not None:
        root = args.root.resolve()
    else:
        root = find_project_root(Path.cwd())
        if root is None:
            script_based_root = find_project_root(Path(__file__).resolve().parent)
            if script_based_root is not None:
                root = script_based_root
            else:
                print(
                    "Could not auto-detect project root. Use --root with the folder containing Models/."
                )
                return 1

    notebooks = discover_notebooks(root)

    if not notebooks:
        print("No notebooks found under Models/.")
        return 1

    print(f"Found {len(notebooks)} notebooks")

    if args.fix_cell_ids:
        changed = fix_ids(notebooks)
        print(f"Cell ID normalization updated {len(changed)} notebook(s)")

    issues = audit_ids_raw(notebooks)
    if issues:
        print("Cell ID audit: FAIL")
        for issue in issues:
            print(
                f"  {issue.path.as_posix()} - cell {issue.cell_number}: {issue.issue_type} id"
            )
        if not args.fix_cell_ids:
            print("Hint: rerun with --fix-cell-ids")
    else:
        print("Cell ID audit: PASS")

    execution_failures: list[ExecutionFailure] = []
    if not args.no_run:
        execution_failures = execute_notebooks(notebooks, timeout=args.timeout)

    print("SUMMARY")
    print(f"  Notebooks: {len(notebooks)}")
    print(f"  ID issues: {len(issues)}")
    print(f"  Execution failures: {len(execution_failures)}")

    if execution_failures:
        for failure in execution_failures:
            print(f"  {failure.path.as_posix()}: {failure.message}")

    if issues or execution_failures:
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
