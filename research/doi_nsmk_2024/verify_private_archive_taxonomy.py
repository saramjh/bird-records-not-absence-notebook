#!/usr/bin/env python3
"""Verify aggregate taxonomic interpretation of a private, fixed-DOI GBIF archive.

Run: python research/doi_nsmk_2024/verify_private_archive_taxonomy.py PATH_TO_ZIP
Only totals and categorical counts are printed; no record IDs or localities.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import sys
import zipfile
from collections import Counter
from pathlib import Path

ARCHIVE_SHA256 = "9ed28c2cfb96d83a0f0bdcba90598474efc1f34f675619c049da308ffce8c098"
ARCHIVE_BYTES = 497529


def rows_from_zip(archive: zipfile.ZipFile, member: str) -> list[dict[str, str]]:
    with archive.open(member) as handle:
        text = io.TextIOWrapper(handle, encoding="utf-8-sig", newline="")
        return list(csv.DictReader(text, delimiter="\t"))


def audit(archive_path: Path) -> dict[str, object]:
    raw = archive_path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if len(raw) != ARCHIVE_BYTES or digest != ARCHIVE_SHA256:
        raise ValueError("Archive is not the pinned GBIF download 10.15468/dl.u7tcq5")

    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        occurrences = rows_from_zip(archive, "occurrence.txt")
        verbatim = rows_from_zip(archive, "verbatim.txt")

    cohort = [row for row in occurrences if row["year"] == "2024"]
    interpreted_birds = [row for row in cohort if row["class"] == "Aves"]
    unresolved = [row for row in cohort if not row["class"]]
    unresolved_ids = {row["gbifID"] for row in unresolved}
    matching_verbatim = [row for row in verbatim if row["gbifID"] in unresolved_ids]
    ranks = Counter(row.get("taxonRank") or "UNREPORTED" for row in cohort)

    if len(occurrences) != 3359 or len(cohort) != 3207:
        raise ValueError("Original record totals do not match the pinned cohort")
    if len(interpreted_birds) != 3199 or len(unresolved) != 8:
        raise ValueError("Interpreted bird versus unresolved taxon counts changed")
    if any(row["class"] not in ("Aves", "") for row in cohort):
        raise ValueError("Another interpreted taxonomic class is present")
    if any(row["scientificName"] or row["taxonRank"] for row in unresolved):
        raise ValueError("Unresolved cohort interpretation no longer has blank names/ranks")
    if len(unresolved_ids) != 8 or len(matching_verbatim) != 8:
        raise ValueError("Unresolved records do not have a one-to-one verbatim match")
    if any(not row["scientificName"] for row in matching_verbatim):
        raise ValueError("A verbatim scientific-name string was unexpectedly missing")
    if any(row["occurrenceStatus"] != "PRESENT" or row["basisOfRecord"] != "HUMAN_OBSERVATION" for row in cohort):
        raise ValueError("The 2024 presence or observation basis changed")
    if any(row["coordinateUncertaintyInMeters"] for row in cohort):
        raise ValueError("The 2024 cohort no longer has entirely unreported coordinate uncertainty")
    if ranks != Counter({"SPECIES": 3160, "VARIETY": 23, "SUBSPECIES": 16, "UNREPORTED": 8}):
        raise ValueError("Interpreted taxon rank distribution changed")

    return {
        "status": "PASS_EXACT_GBIF_ARCHIVE_INTERPRETED_TAXONOMY",
        "download_doi": "10.15468/dl.u7tcq5",
        "archive_sha256": digest,
        "total_occurrences": len(occurrences),
        "year_2024_occurrences": len(cohort),
        "year_2024_interpreted_aves": len(interpreted_birds),
        "year_2024_interpreted_class_missing": len(unresolved),
        "unresolved_records_with_verbatim_name_string": len(matching_verbatim),
        "year_2024_rank_counts": dict(sorted(ranks.items())),
        "year_2024_coordinate_uncertainty_unreported": len(cohort),
        "original_record_ids_or_coordinates_emitted": False,
        "non_aves_unresolved_assumption": "NOT_INFERRED",
    }


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: verify_private_archive_taxonomy.py PATH_TO_GBIF_ZIP")
    print(json.dumps(audit(Path(sys.argv[1])), sort_keys=True))


if __name__ == "__main__":
    main()
