# Results

`expected/` stores the committed numerical baseline of the executable compact demo. `paper_data/` stores small CSV source records for selected manuscript-level result tables. The former is validated by `tests/validate_demo.py`; the latter is included for transparency and should not be read as a full reproduction of the 334-case evaluation.


## M18 manuscript revision

The M18 revision updates the phase origins of 33 of the 334 research cases. The 12 compact demonstration cases are outside this subset. Historical comparison rows retain their original identifiers. The M18 rows in the full-study tables in results/paper_data report averages over ten splits with 267 training and 67 test cases per split. The demo fits its own models on the compact data.
