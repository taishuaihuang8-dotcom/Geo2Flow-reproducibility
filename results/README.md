# Results

`expected/` stores the committed numerical baseline of the executable compact demo. `paper_data/` stores small CSV source records for selected manuscript-level result tables. The former is validated by `tests/validate_demo.py`; the latter is included for transparency and should not be read as a full reproduction of the 334-case evaluation.


## Geo2Flow v0.1.2

We recalculated the phase origins for 33 of the 334 CFD cases using each case's lift-coefficient history and updated the full-study results. The 12 compact demonstration cases are outside this subset. Historical comparison rows retain their original identifiers. The rows labeled Geo2Flow-v0.1.2 in the full-study tables in results/paper_data report averages over ten splits with 267 training and 67 test cases per split. The demo fits its own models on the compact data.

Cases 823 and 911 are duplicates that can occur on opposite sides of a split. Case 894 uses the corrected snapshot window. For reproducibility, record the commit used for these tables, which differ from the archived release.
