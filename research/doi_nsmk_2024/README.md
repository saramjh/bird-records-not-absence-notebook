# Fixed-DOI bird-record grid example (research prototype and author preparation)

This folder retains the earlier research prototype for Environmental Data Science Book [idea #14](https://github.com/eds-book/notebooks-ideas/issues/14). The repository-root [`notebook.ipynb`](../../notebook.ipynb) now uses the same fixed-DOI 2024 cohort as the **canonical author-side preparation draft**. The existing [preparation PR #1](https://github.com/saramjh/bird-records-not-absence-notebook/pull/1) is still open as a Draft. This is not an accepted, peer-reviewed or published EDS Book notebook, and current-head Binder readiness has not been established.

## Where the numbers come from

- **Occurrence download:** GBIF [10.15468/dl.u7tcq5](https://doi.org/10.15468/dl.u7tcq5), from National Science Museum of Korea dataset [10.15468/ya2fjz](https://doi.org/10.15468/ya2fjz). The verified GBIF download archive has 3,359 records and SHA-256 `9ed28c2cfb96d83a0f0bdcba90598474efc1f34f675619c049da308ffce8c098`.
- **Source rights:** The archived occurrence records were verified as CC0. No photographs, recordings, exact record coordinates, observer names, occurrence IDs or raw downloaded ZIP are included in this candidate.
- **2024 analysis cohort:** 3,207 matching human-observation records, each with *unreported* coordinate uncertainty. The UTM Zone 52N (EPSG:32652) aggregation gives 206 occupied 10 km grid cells and 49 occupied 50 km grid cells.

The 10 km and 50 km cells are choices made for this exercise. They **do not establish location accuracy**, survey effort, bird abundance, current habitat use, or biological absence in unfilled cells. The 3,207-record cohort must not be mixed with the repository's earlier, non-random first-page demonstration, in which 50 records passed a separately defined reported-uncertainty screen.

## Files and checks

`doi_nsmk_unknown_precision_prototype.ipynb` is the earlier four-code-cell research version. `verified_unknown_precision_grid_candidate.json` holds the shared derived grid counts and source metadata. `test_doi_nsmk_notebook_local.py` checks this folder's prototype. The root [`notebook.ipynb`](../../notebook.ipynb) is the current canonical preparation draft; `verify_canonical_notebook_local.py` runs its four code cells in a temporary directory and checks the resulting aggregate-only SVG. Neither local script requires a network connection.

From the repository root, run:

```sh
python research/doi_nsmk_2024/test_doi_nsmk_notebook_local.py
python research/doi_nsmk_2024/verify_canonical_notebook_local.py
python -m unittest discover -p 'test_*.py'
```

A separate Windows isolated environment has executed the four cells in a real Jupyter kernel using nbclient 0.10.2 and ipykernel 6.29.5, with an SVG display output. That confirms a local kernel run, **not** a current-head public Binder run or the publisher's production build.

## Editorial status

This folder is retained for research provenance and comparison with the canonical root draft. The earlier editor invitation to prepare a working draft does not mean that Editor-in-Chief review has begun or that the notebook has been accepted. Before requesting review, check source attribution, the unreported coordinate uncertainty, the educational interpretation and actual Binder environment readiness. The repository's older non-random first-page example remains a separate dataset and should not be combined with this fixed DOI cohort.

Generative AI assisted in creating the checks, example and explanatory text under author direction. Dataset identity, rights and numerical claims were checked against the primary GBIF source. The author remains responsible for the final scientific and editorial review.
