# Changelog

## 0.1.0 - 2026-08-22

- Initial public-release candidate.
- Added a 12-case CFD-derived demonstration for U, V, and P flow fields.
- Added modular NumPy implementations of the geometry, DMD, POD, principal-component, ridge-regression, and reconstruction stages.
- Added deterministic splits, baseline validation, compact data documentation, and checksum records.


## Geo2Flow v0.1.2

We recalculated the phase origins for 33 of the 334 CFD cases using each case's lift-coefficient history and updated the full-study results. The 12 compact demonstration cases are outside this subset. Historical comparison rows retain their original identifiers. The rows labeled Geo2Flow-v0.1.2 in the full-study tables in results/paper_data report averages over ten splits with 267 training and 67 test cases per split. The demo fits its own models on the compact data.

## Geometry update on main

The working branch uses a logistic horizontal coordinate and an exponential decay with absolute vertical distance. Both channels are zero inside the girder. We regenerated the compact geometry arrays and demo benchmarks and updated the main-study rows labeled Geo2Flow-v0.1.2 across the ten original splits. Cases 823 and 911 are duplicates that can occur on opposite sides of a split. Case 894 uses the corrected snapshot window.

The version identifier is retained. The original v0.1.2 release and Zenodo snapshot predate this correction. Cite the Git commit when using these revised results.
