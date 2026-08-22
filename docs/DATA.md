# Data availability and provenance

## Included data

This repository includes compact data needed to execute and validate the released 12-case demo. The data were produced from the processed window snapshots in the M16-0 data lineage and remapped to a 32 by 24 common spatial grid. The three field packs use an identical ordered case list and geometry representation.

The `results/expected/` records are committed numerical baselines. The `results/paper_data/` CSV files are compact source records retained for traceability of selected manuscript-level tables; they do not constitute a complete independent rerun of the 334-case study.

## Excluded data

The complete processed CFD window collection, full DMD/POD libraries, raw OpenFOAM cases, meshes, and intermediate solver files are excluded because they are multi-gigabyte collections. They should be released, if approved, through a versioned data archive rather than through Git.

## Citation and request route

Users must cite the associated manuscript and the versioned repository release. Requests for the full processed collection should be directed to the corresponding author, subject to data-ownership and storage approval.
