# Reproducibility protocol

1. Install the dependency listed in `requirements.txt`.
2. Run `python examples/demo_prediction.py --output results/demo_run`.
3. Run `python tests/validate_demo.py --output results/demo_run`.
4. Inspect `results/demo_run/demo_reconstruction_summary.csv` and compare it with the committed expected summary.

The demo uses three positive-frequency DMD modes, eight POD fluctuation modes, and eight principal components because each partition has only ten training cases. These settings are specific to the compact release demo and are not the 334-case manuscript-evaluation configuration.

The test compares the DMD and POD modal-reconstruction and geometry-driven-prediction RMSE values. It does not validate raw CFD calculation, mesh generation, or the full manuscript-scale experimental protocol.
