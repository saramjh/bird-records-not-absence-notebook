#!/usr/bin/env python3
"""Verify the root DOI-backed preparation notebook without retaining its output.

Run from any directory with an installed Python interpreter:
    python research/doi_nsmk_2024/verify_canonical_notebook_local.py

This is an author-side execution check. It does not test Binder, the
EDS Book publication build, or whether source coordinate uncertainty is known.
"""
from __future__ import annotations

from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree
import json
import os
import shutil
import sys


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
ROOT_NOTEBOOK = REPOSITORY_ROOT / "notebook.ipynb"
ROOT_AGGREGATE = (
    REPOSITORY_ROOT
    / "research"
    / "doi_nsmk_2024"
    / "verified_unknown_precision_grid_candidate.json"
)
OUTPUT_NAME = "doi_nsmk_unknown_precision_grid_comparison.svg"


def notebook_code_cells(document: dict) -> list[dict]:
    """Check the published preparation notebook shape before executing code."""
    assert document.get("nbformat") == 4
    assert document.get("nbformat_minor", 0) >= 5
    cells = document["cells"]
    assert len(cells) == 8, "Unexpected canonical notebook structure"
    assert all(cell.get("cell_type") in {"markdown", "code"} for cell in cells)
    code = [cell for cell in cells if cell["cell_type"] == "code"]
    assert [cell.get("id") for cell in code] == [
        "load", "checks", "svg", "summary"
    ], "Unexpected canonical code-cell order"
    for cell in code:
        assert cell.get("execution_count") is None
        assert cell.get("outputs") == []
        assert isinstance(cell.get("source"), (str, list))
    return code


def run_canonical() -> dict:
    assert ROOT_NOTEBOOK.is_file(), f"Missing canonical {ROOT_NOTEBOOK}"
    assert ROOT_AGGREGATE.is_file(), f"Missing source {ROOT_AGGREGATE}"
    document = json.loads(ROOT_NOTEBOOK.read_text(encoding="utf-8"))
    code = notebook_code_cells(document)
    input_bytes = ROOT_AGGREGATE.read_bytes()
    aggregate = json.loads(input_bytes)
    assert aggregate["source_download_doi"] == "10.15468/dl.u7tcq5"
    assert aggregate["source_dataset_doi"] == "10.15468/ya2fjz"
    assert aggregate["accepted_count"] == 3207
    assert aggregate["unreported_coordinate_uncertainty_count"] == 3207
    assert aggregate["original_coordinates_released"] is False
    assert aggregate["original_record_ids_released"] is False
    assert aggregate["original_observer_information_released"] is False
    assert aggregate["binder_and_editorial_review_complete"] is False

    old_cwd = Path.cwd()
    stdout = StringIO()
    with TemporaryDirectory(prefix="eds-canonical-offline-") as scratch:
        temp_root = Path(scratch)
        data_dir = temp_root / "research" / "doi_nsmk_2024"
        data_dir.mkdir(parents=True)
        source_copy = data_dir / ROOT_AGGREGATE.name
        source_copy.write_bytes(input_bytes)
        assert sha256(source_copy.read_bytes()).digest() == sha256(input_bytes).digest()

        namespace = {"__name__": "__main__"}
        try:
            os.chdir(temp_root)
            with redirect_stdout(stdout):
                for cell in code:
                    source = cell["source"]
                    if isinstance(source, list):
                        source = "".join(source)
                    exec(compile(source, f"{ROOT_NOTEBOOK.name}#{cell['id']}", "exec"),
                         namespace, namespace)
        finally:
            os.chdir(old_cwd)

        result_svg = data_dir / OUTPUT_NAME
        assert result_svg.is_file(), "Canonical SVG was not created"
        svg_bytes = result_svg.read_bytes()
        assert len(svg_bytes) > 10000, "SVG output is unexpectedly short"
        root = ElementTree.fromstring(svg_bytes)
        assert root.tag == "{http://www.w3.org/2000/svg}svg"
        assert len(namespace["fine"]) == 206
        assert len(namespace["coarse"]) == 49
        assert sum(n for _, _, n in namespace["fine"]) == 3207
        assert sum(n for _, _, n in namespace["coarse"]) == 3207
        svg_text = svg_bytes.decode("utf-8").lower()
        assert "206 occupied" in svg_text and "49 occupied" in svg_text
        assert "blank" in svg_text and "not establish" in svg_text
        assert "coordinates_are_verified_to_grid_resolution" in aggregate
        result = {
            "status": "AUTHOR_OFFLINE_CANONICAL_EXECUTION_PASS",
            "notebook": "notebook.ipynb",
            "code_cells_executed": len(code),
            "source_download_doi": aggregate["source_download_doi"],
            "source_sha256": sha256(input_bytes).hexdigest(),
            "records": aggregate["accepted_count"],
            "occupied_cells_10km": len(namespace["fine"]),
            "occupied_cells_50km": len(namespace["coarse"]),
            "svg_bytes": len(svg_bytes),
            "svg_sha256": sha256(svg_bytes).hexdigest(),
            "python_version": ".".join(map(str, sys.version_info[:3])),
            "rendered_only_in_temporary_directory": True,
            "binder_verified": False,
            "eds_book_editorial_reviewed": False,
        }
    return result


if __name__ == "__main__":
    print(json.dumps(run_canonical(), sort_keys=True))
