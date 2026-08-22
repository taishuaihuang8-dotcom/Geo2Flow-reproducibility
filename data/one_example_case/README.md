# Single-case inspection data

The files in this directory were extracted from the released 12-case packs for case 800. Each file contains one leading sample dimension and one field-specific flow snapshot sequence together with the corresponding geometry, mask, DMD variables, and POD variables.

The files can be regenerated without external data using:

```text
python examples/extract_one_case.py --case 800 --output data/one_example_case
```

They are supplied for array inspection and tutorial use. The executable train--test demonstration remains based on all twelve cases in `data/demo_cases/`.
