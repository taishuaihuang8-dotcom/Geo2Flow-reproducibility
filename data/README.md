# Released data

`demo_cases/` contains three compact CFD-derived packs, one each for the U, V, and P fields. Every pack holds the same twelve cases on a 32 by 24 grid over 550 sampling instants. Each pack also contains the geometry representation, fluid mask, retained DMD variables, and retained POD variables needed by `examples/demo_prediction.py`.

`one_example_case/` contains the same arrays for case 800, separated by field for direct inspection. It is derived entirely from the released compact packs and does not introduce an additional data source.

`manifests/` records the selected cases and retained DMD spectral parameters. The 12-case selections span approximately uniform ranks of the ordered 334-case geometry list.

The data are CFD-derived research artifacts. They may be used for research, education, and software verification with citation of the associated article and versioned repository. They are licensed under CC BY 4.0; see `LICENSE.md`. They are not licensed by the repository MIT License. A versioned repository release and archival DOI will be added before public release.
