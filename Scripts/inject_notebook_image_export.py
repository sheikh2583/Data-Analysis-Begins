from __future__ import annotations

from pathlib import Path

import nbformat
from nbformat.v4 import new_code_cell

MARKER_START = "# === AUTO IMAGE EXPORT: START ==="
MARKER_END = "# === AUTO IMAGE EXPORT: END ==="


def build_export_cell(model_name: str, notebook_name: str) -> str:
    return f'''{MARKER_START}
from pathlib import Path
import re
import matplotlib.pyplot as plt

MODEL_NAME = "{model_name}"
NOTEBOOK_NAME = "{notebook_name}"


def _find_project_root(start: Path) -> Path:
    current = start.resolve()
    for candidate in [current, *current.parents]:
        if (candidate / "Models").is_dir() and (candidate / "Results").is_dir():
            return candidate
    return current


PROJECT_ROOT = _find_project_root(Path.cwd())
FIGURES_DIR = PROJECT_ROOT / "Results" / "figures" / MODEL_NAME / NOTEBOOK_NAME
CONFUSION_DIR = PROJECT_ROOT / "Results" / "confusion_matrices" / MODEL_NAME / NOTEBOOK_NAME
FIGURES_DIR.mkdir(parents=True, exist_ok=True)
CONFUSION_DIR.mkdir(parents=True, exist_ok=True)


def _choose_target_dir(fig) -> Path:
    titles = []
    for ax in fig.get_axes():
        title = (ax.get_title() or "").strip().lower()
        if title:
            titles.append(title)
    if any("confusion matrix" in t for t in titles):
        return CONFUSION_DIR
    return FIGURES_DIR


def _slugify(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "_", value)
    value = value.strip("_")
    return value or "figure"


def _figure_base_name(fig) -> str:
    candidates = []

    suptitle = getattr(fig, "_suptitle", None)
    if suptitle is not None:
        text = (suptitle.get_text() or "").strip()
        if text:
            candidates.append(text)

    for ax in fig.get_axes():
        title = (ax.get_title() or "").strip()
        if title:
            candidates.append(title)

    normalized = [c.lower() for c in candidates]
    if any("confusion matrix" in c for c in normalized):
        return "confusion_matrix"
    if any("classification report" in c for c in normalized):
        return "classification_report_metrics"
    if any("feature importance" in c for c in normalized):
        return "feature_importance_analysis"
    if any("correlation heatmap" in c for c in normalized):
        return "correlation_heatmap"

    if candidates:
        return _slugify(candidates[0])
    return "figure"


if not getattr(plt, "_ml_lab_export_patch", False):
    _original_show = plt.show
    _export_state = {{"name_counts": {{}}, "exported_figure_ids": set()}}

    def _auto_export_show(*args, **kwargs):
        for fig_num in plt.get_fignums():
            fig = plt.figure(fig_num)
            fig_obj_id = id(fig)
            if fig_obj_id in _export_state["exported_figure_ids"]:
                continue

            target_dir = _choose_target_dir(fig)
            base_name = _figure_base_name(fig)
            name_key = f"{{target_dir.as_posix()}}::{{base_name}}"
            _export_state["name_counts"][name_key] = _export_state["name_counts"].get(name_key, 0) + 1
            seq = _export_state["name_counts"][name_key]

            if seq == 1:
                file_name = f"{{base_name}}.png"
            else:
                file_name = f"{{base_name}}_{{seq:02d}}.png"

            output_path = target_dir / file_name
            fig.savefig(output_path, dpi=300, bbox_inches="tight")
            _export_state["exported_figure_ids"].add(fig_obj_id)
            print(f"Saved figure: {{output_path.as_posix()}}")
        return _original_show(*args, **kwargs)

    plt.show = _auto_export_show
    plt._ml_lab_export_patch = True

print(f"Image export enabled for {{MODEL_NAME}}/{{NOTEBOOK_NAME}}")
print(f"Figures folder: {{FIGURES_DIR.as_posix()}}")
print(f"Confusion matrices folder: {{CONFUSION_DIR.as_posix()}}")
# === AUTO IMAGE EXPORT: END ==='''


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    notebooks = sorted((root / "Models").glob("**/*.ipynb"))

    updated = []

    for notebook_path in notebooks:
        model_name = notebook_path.parent.name
        notebook_name = notebook_path.stem

        nb = nbformat.read(notebook_path, as_version=4)

        export_source = build_export_cell(model_name, notebook_name)
        export_cell = new_code_cell(source=export_source)
        export_cell.setdefault("metadata", {})["language"] = "python"

        existing_index = None
        for idx, cell in enumerate(nb.cells):
            if cell.get("cell_type") != "code":
                continue
            source = "".join(cell.get("source", [])) if isinstance(cell.get("source"), list) else str(cell.get("source", ""))
            if MARKER_START in source and MARKER_END in source:
                existing_index = idx
                break

        if existing_index is None:
            insert_at = 1 if len(nb.cells) > 0 else 0
            nb.cells.insert(insert_at, export_cell)
        else:
            nb.cells[existing_index] = export_cell

        nbformat.write(nb, notebook_path)
        updated.append(notebook_path)

    print(f"Updated {len(updated)} notebook(s)")
    for path in updated:
        print(path.as_posix())


if __name__ == "__main__":
    main()
