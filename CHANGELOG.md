# Changelog

## 0.1.0 - 2026-08-22

- Initial public-release candidate.
- Added a 12-case CFD-derived demonstration for U, V, and P flow fields.
- Added modular NumPy implementations of the geometry, DMD, POD, principal-component, ridge-regression, and reconstruction stages.
- Added deterministic splits, baseline validation, compact data documentation, and checksum records.


## M18 manuscript revision

The M18 revision updates the phase origins of 33 of the 334 research cases. The 12 compact demonstration cases are outside this subset. Historical comparison rows retain their original identifiers. The M18 rows in the full-study tables in results/paper_data report averages over ten splits with 267 training and 67 test cases per split. The demo fits its own models on the compact data.
