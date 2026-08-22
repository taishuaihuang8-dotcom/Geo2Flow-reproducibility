"""Run the released 12-case Geo2Flow software demonstration.

This program is intentionally separate from the manuscript-scale evaluation.
It fits a small, deterministic eight-component version of the workflow over
the released 12 CFD-derived cases and writes a six-row reconstruction summary.
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src import dmd, geometry, pca, pod, reconstruction  # noqa: E402


FIELDS = ("P", "U", "V")
SEEDS = (20260531, 20260537, 20260543, 20260549, 20260555,
         20260561, 20260567, 20260573, 20260579, 20260585)
WINDOW = (-0.5, 1.0, -0.5, 0.5)


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def load_pack(field: str) -> dict[str, np.ndarray]:
    path = ROOT / "data" / "demo_cases" / f"flow_{field}_12cases_32x24_550steps.npz"
    with np.load(path, allow_pickle=False) as archive:
        return {name: archive[name] for name in archive.files}


def predict_branch(features_train: np.ndarray, features_test: np.ndarray, targets_train: np.ndarray) -> np.ndarray:
    return reconstruction.predict_pca_target(features_train, targets_train, features_test, components=8)


def evaluate_field(field: str) -> list[dict[str, object]]:
    pack = load_pack(field)
    geometry_all = np.stack(
        [geometry.five_channel_geometry(value, WINDOW, 32, 24)[0] for value in pack["eta"]]
    )
    dmd_model_errors: list[float] = []
    dmd_decomposition_errors: list[float] = []
    pod_model_errors: list[float] = []
    pod_decomposition_errors: list[float] = []

    for seed in SEEDS:
        train, test = reconstruction.split_indices(len(pack["case_num"]), seed)
        feature_model = pca.fit(geometry_all[train], 8)
        features_train = pca.transform(feature_model, geometry_all[train])
        features_test = pca.transform(feature_model, geometry_all[test])

        c0_pred = predict_branch(features_train, features_test, pack["c0"][train])
        chi_pred = predict_branch(features_train, features_test, pack["chi"][train])
        temporal_train = np.stack([dmd.temporal_factor_matrix(value, pack["t_rel_by_case"][index]) for index, value in zip(train, pack["lambda_complex"][train])])
        temporal_pred = predict_branch(features_train, features_test, temporal_train)
        mean_pred = predict_branch(features_train, features_test, pack["pod_mean"][train])
        coefficient_pred = predict_branch(features_train, features_test, pack["pod_coeff"][train])
        modes_pred = predict_branch(features_train, features_test, pack["pod_modes"][train])

        for local, index in enumerate(test):
            reference = pack["flow"][index]
            mask = np.broadcast_to(pack["fluid_mask"][index][:, None], reference.shape)
            dmd_model = dmd.reconstruct(c0_pred[local], chi_pred[local], temporal_pred[local])
            dmd_decomposition = dmd.reconstruct(
                pack["c0"][index], pack["chi"][index],
                dmd.temporal_factor_matrix(pack["lambda_complex"][index], pack["t_rel_by_case"][index]),
            )
            pod_model = pod.reconstruct(mean_pred[local], coefficient_pred[local], modes_pred[local])
            pod_decomposition = pod.reconstruct(pack["pod_mean"][index], pack["pod_coeff"][index], pack["pod_modes"][index])
            dmd_model_errors.append(reconstruction.masked_rmse(dmd_model, reference, mask))
            dmd_decomposition_errors.append(reconstruction.masked_rmse(dmd_decomposition, reference, mask))
            pod_model_errors.append(reconstruction.masked_rmse(pod_model, reference, mask))
            pod_decomposition_errors.append(reconstruction.masked_rmse(pod_decomposition, reference, mask))

    return [
        {"route": "DMD", "field": field, "modal_reconstruction_rmse": float(np.mean(dmd_decomposition_errors)), "geometry_driven_prediction_rmse": float(np.mean(dmd_model_errors))},
        {"route": "POD", "field": field, "modal_reconstruction_rmse": float(np.mean(pod_decomposition_errors)), "geometry_driven_prediction_rmse": float(np.mean(pod_model_errors))},
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the compact Geo2Flow demonstration.")
    parser.add_argument("--output", default=str(ROOT / "results" / "generated"), help="Directory for a new result summary.")
    args = parser.parse_args()
    output = Path(args.output).resolve()
    output.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, object]] = []
    for field in FIELDS:
        rows.extend(evaluate_field(field))
    write_csv(output / "demo_reconstruction_summary.csv", rows)
    print(f"WROTE {output / 'demo_reconstruction_summary.csv'}")


if __name__ == "__main__":
    main()
