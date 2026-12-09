# Fixed-DOI bird-record grid example (author review candidate)

This folder is a **separate research candidate** for the Environmental Data Science Book proposal [#14](https://github.com/eds-book/notebooks-ideas/issues/14). The canonical `notebook.ipynb` at the repository root has not been replaced. This example is not yet the EDS Book submission, a peer-reviewed result, or a Binder-tested branch.

## Where the numbers come from

- **Occurrence download:** GBIF [10.15468/dl.u7tcq5](https://doi.org/10.15468/dl.u7tcq5), from National Science Museum of Korea dataset [10.15468/ya2fjz](https://doi.org/10.15468/ya2fjz). The verified GBIF download archive has 3,359 records and SHA-256 `9ed28c2cfb96d83a0f0bdcba90598474efc1f34f675619c049da308ffce8c098`.
- **Source rights:** The archived occurrence records were verified as CC0. No photographs, recordings, exact record coordinates, observer names, occurrence IDs or raw downloaded ZIP are included in this candidate.
- **2024 analysis cohort:** 3,207 matching human-observation records, each with *unreported* coordinate uncertainty. The UTM Zone 52N (EPSG:32652) aggregation gives 206 occupied 10 km grid cells and 49 occupied 50 km grid cells.

The 10 km and 50 km cells are choices made for this exercise. They **do not establish location accuracy**, survey effort, bird abundance, current habitat use, or biological absence in unfilled cells. The 3,207-record cohort must not be mixed with the repository's earlier, non-random first-page demonstration, in which 50 records passed a separately defined reported-uncertainty screen.

## Files and checks

`doi_nsmk_unknown_precision_prototype.ipynb` contains the four-code-cell learning activity. `verified_unknown_precision_grid_candidate.json` contains derived grid counts and source metadata. The SVG is the aggregate visual output; `test_doi_nsmk_notebook_local.py` executes all four cells and validates the image and source SHA values without accessing the network.

From the repository root, run:

```sh
python research/doi_nsmk_2024/test_doi_nsmk_notebook_local.py
python -m unittest discover -p 'test_*.py'
```

A separate Windows isolated environment has executed the four cells in a real Jupyter kernel using nbclient 0.10.2 and ipykernel 6.29.5, with an SVG display output. That confirms a local kernel run, **not** a current-head public Binder run or the publisher's production build.

## Editorial status

This is an optional author-side candidate for a future revision. The editor has invited an initial working draft for reproducibility review, but no review acceptance is implied. Integration into the canonical root notebook requires a deliberate decision on the exercise's scope, source attribution, the missing reported coordinate-uncertainty field, and the final published environment. Do not switch the first-page screening results to this cohort without rewriting the interpretation and tests.

Generative AI assisted in creating the checks, example and explanatory text under author direction. Dataset identity, rights and numerical claims were checked against the primary GBIF source. The author remains responsible for the final scientific and editorial review.
