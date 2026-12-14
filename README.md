# Geo2Flow

Geo2Flow is a compact reproducibility package for geometry-driven prediction of time-resolved flow fields around single-box-girder cross-sections. The released demonstration implements the following data path:

`five-channel geometry -> DMD/POD reduced variables -> principal-component compression -> multi-output ridge regression -> full-flow reconstruction`.

## What this repository reproduces

- A self-contained 12-case, three-field demonstration derived from the processed CFD data lineage.
- Deterministic 80:20 partitions under ten fixed random seeds.
- DMD and POD reconstruction baselines and geometry-driven prediction summaries.
- Exact verification of the released demo summary against committed reference values.
- Rebuild instructions for the compact packs when the separately stored processed windows are available.

The demo is a software-validation artifact. It is **not** the 334-case manuscript evaluation, and its errors must not be cited as manuscript results.

## Repository layout

- `src/`: geometry encoding, DMD, POD, principal-component compression, ridge regression, and reconstruction routines.
- `examples/`: executable demo and single-case extraction utility.
- `data/`: compact 12-case derived data, one extracted example case, and input manifests.
- `models/`: model policy and an empty placeholder for future versioned released models.
- `results/`: committed baseline tables and compact manuscript-result source tables.
- `tests/`: numerical validator for a completed demo run.
- `docs/`: data, reproducibility, and release-boundary documentation.
- `configs/`: explicit demo configuration.

## Installation

```text
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
```

## Run and verify the demo

```text
python examples/demo_prediction.py --output results/demo_run
python tests/validate_demo.py --output results/demo_run
```

The generated summary is compared against `results/expected/demo_reconstruction_summary.csv` using a numerical tolerance of `1e-8`.

## Inspect one case

The repository includes `data/one_example_case/` for case 800. To extract another released case:

```text
python examples/extract_one_case.py --case 91 --output data/one_example_case
```

## Data scope

The full processed CFD windows and complete DMD/POD libraries are large collections and are not bundled with this Git repository. See `docs/DATA.md` for the release boundary, intended use, and citation requirements.

## License and citation

The source code is distributed under the MIT License. The CFD-derived demonstration data have separate use terms described in `docs/DATA.md`; do not assume that the code license applies to the data. 


## Geo2Flow v0.1.2

We recalculated the phase origins for 33 of the 334 CFD cases using each case's lift-coefficient history and updated the full-study results. The 12 compact demonstration cases are outside this subset. Historical comparison rows retain their original identifiers. The rows labeled Geo2Flow-v0.1.2 in the full-study tables in results/paper_data report averages over ten splits with 267 training and 67 test cases per split. The demo fits its own models on the compact data.

## Geometry update on main

The working branch uses a logistic horizontal coordinate and an exponential decay with absolute vertical distance. Both channels are zero inside the girder. We regenerated the compact geometry arrays and demo benchmarks and updated the main-study rows labeled Geo2Flow-v0.1.2 across the ten original splits. Cases 823 and 911 are duplicates that can occur on opposite sides of a split. Case 894 uses the corrected snapshot window.

The version identifier is retained. The original v0.1.2 release and Zenodo snapshot predate this correction. Cite the Git commit when using these revised results.
