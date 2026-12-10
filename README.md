# When a bird map looks empty: DOI-backed evidence exercise

**Author:** Jihun Oh · [EDS Book idea #14](https://github.com/eds-book/notebooks-ideas/issues/14) · [author-owned preparation PR #1](https://github.com/saramjh/bird-records-not-absence-notebook/pull/1)

**Status:** Author preparation draft. This repository is **not** an accepted, peer-reviewed or published EDS Book notebook. No use in classrooms or learner outcomes is claimed.

## Run the canonical exercise

Open `notebook.ipynb` from this repository's root directory on JupyterLab/Binder. Its four Python code cells use a versioned, citable GBIF occurrence **download** and only the **derived, aggregate-only** input included in this repository. The live GBIF first-page API is not queried by the notebook.

- **Download DOI:** [10.15468/dl.u7tcq5](https://doi.org/10.15468/dl.u7tcq5), National Science Museum of Korea dataset [10.15468/ya2fjz](https://doi.org/10.15468/ya2fjz).
- **Original DwC-A ZIP:** 3,359 occurrence rows, SHA-256 `9ed28c2cfb96d83a0f0bdcba90598474efc1f34f675619c049da308ffce8c098`. The original ZIP is **not** redistributed here.
- **GBIF download retention (verified 10 December 2026):** The [original GBIF download metadata](https://api.gbif.org/v1/occurrence/download/0015299-260903145123482) confirms the DOI, 3,359 source records and a scheduled `eraseAfter` of **2027-03-13T02:02:56.647Z** (11:02 KST). This provider retention timestamp does **not** establish that the ZIP has already expired or will certainly be deleted then. The DOI and metadata remain a citation, but the original ZIP may not stay downloadable indefinitely. The checked-in aggregate supports running this teaching notebook without that ZIP; it does **not** preserve a complete raw-data reprocessing path. Longer-term preservation or re-download would require an appropriate original-source route, source integrity checks and record-level rights/privacy review. Do not substitute a current mutable GBIF search result for this fixed DOI.
- **2024 teaching selection:** 3,207 human-observation rows with source geospatial flags and present status. GBIF's interpreted class is `Aves` for 3,199 of them; eight lack interpreted class, scientific name and rank, although their verbatim source names are present. The illustrative grid retains all 3,207 records, so it is **not a taxonomically verified bird-only subset**. The original archive's occurrence licences were checked as CC0. No photos, audio, observation IDs, observer names or fine coordinates are redistributed.
- **Important limitation:** All 3,207 records lack reported coordinate-uncertainty values. Missing is **unknown**, not zero. Neither 10 km nor 50 km aggregation certifies location precision.
- **Illustrative visual result:** 206 occupied 10 km grid cells versus 49 occupied 50 km cells. Both describe **record coverage**, not actual bird abundance, a current range, confirmed field locality or observed absence.

The aggregated and SHA-pinned input is `research/doi_nsmk_2024/verified_unknown_precision_grid_candidate.json`. The reproducible source checks and original research prototype remain in `research/doi_nsmk_2024/`; the root `notebook.ipynb` is the canonical preparation draft. Earlier non-random first-page evidence and historical Binder claims can be inspected in the repository's prior commits, rather than reinterpreted as part of this DOI cohort.

## Verification

From the repository root:

```sh
python -m unittest discover -p 'test_*.py'
python research/doi_nsmk_2024/test_doi_nsmk_notebook_local.py
python research/doi_nsmk_2024/verify_canonical_notebook_local.py
# Requires an independently obtained private copy of the pinned GBIF ZIP:
python research/doi_nsmk_2024/verify_private_archive_taxonomy.py PATH_TO_GBIF_ZIP
```

The third command executes the canonical root `notebook.ipynb` in a temporary directory, checks all four code cells and the generated SVG, and leaves the checked-in files unchanged. On 10 December 2026, it passed on Windows CPython 3.13.1 and separately on the official SHA-256-verified CPython 3.11.9 embeddable runtime. Both produced the same aggregate SVG (SHA-256: `87182b0cc325eea61ae3d6f8f91281c54dc37d2beb43ca58ef3d5e7634123ff5`). A separate negative test confirmed that the spatial check rejects inconsistent 10 km and 50 km grid counts even when the overall record total stays at 3,207. Those checks established local execution only. On 11 December 2026, the exact author preparation commit [`7a7f260`](https://github.com/saramjh/bird-records-not-absence-notebook/commit/7a7f260325866750f8fc1be8dad1c688fc54d573) subsequently reached `built`, `launching` and `ready` on [mybinder.org](https://mybinder.org/v2/gh/saramjh/bird-records-not-absence-notebook/7a7f260325866750f8fc1be8dad1c688fc54d573?labpath=notebook.ipynb). All four notebook code cells completed in its live Jupyter session. The generated SVG was retrieved (30,963 bytes; Linux LF SHA-256 `7149a34ddb69288e29bed019b76ee65088fd5e220eb6ea2c408ae9d2675de552`). A fresh Windows run of the same source and pinned derived aggregate matched that SVG byte-for-byte after normalising CRLF to LF. The original Windows CRLF SVG is 31,227 bytes (SHA-256 `87182b0cc325eea61ae3d6f8f91281c54dc37d2beb43ca58ef3d5e7634123ff5`).

This verifies **current-head Binder execution and logical SVG reproducibility for the tested session**. It does not establish biological absence, independent scientific validation, editor approval or a successful EDS Book production build. The [tested Binder commit](https://mybinder.org/v2/gh/saramjh/bird-records-not-absence-notebook/7a7f260325866750f8fc1be8dad1c688fc54d573?labpath=notebook.ipynb) remains a reproducibility entry point, although future provider availability is not guaranteed.

The inherited EDS Book Python template workflow under `.github/workflows` remains unchanged and is reserved for the Editor-in-Chief. Do not infer editorial approval from passing author tests.

## What students can conclude

The same qualifying public records occupy different numbers of cells when the analyst changes grid size. Blank space means **no qualifying records are drawn in those cells** under this specified input and procedure. It does **not** demonstrate no birds were present, a surveyed zero, habitat unsuitability or a population trend.

This exercise uses a South Korean dataset, but the interpretation issue is general; applying it elsewhere requires independent source, coverage and licence review. KoreAves is the author's separate evidence atlas and is an optional context example, **not** the occurrence-data publisher or evidence of EDS Book endorsement.

## Authorship and source permissions

This notebook and tests were prepared under author direction with ChatGPT assistance for research, code and writing review. Source numbers and rights claims refer to primary GBIF metadata and the hash-checked archive. The original dataset source/licence, full selection predicates, taxonomic interpretation and publication-level reproducibility remain subject to author and EDS Book editorial review.

No third-party photographs, sounds, sensitive locality records, source-authentication credentials or observer-level information are included. Public source attribution alone is not a general licence to republish source attachments.
