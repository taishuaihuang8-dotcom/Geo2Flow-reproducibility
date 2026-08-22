"""Multi-output ridge regression used by the Geo2Flow demonstration."""

from __future__ import annotations

import numpy as np


EPS = 1.0e-12


def fit(features: np.ndarray, targets: np.ndarray, alpha: float = 1.0) -> dict[str, np.ndarray]:
    x = np.asarray(features, dtype=np.float64)
    y = np.asarray(targets, dtype=np.float64)
    mean_x = x.mean(axis=0)
    scale_x = x.std(axis=0)
    scale_x[scale_x < EPS] = 1.0
    mean_y = y.mean(axis=0)
    normalized_x = (x - mean_x) / scale_x
    coefficients = np.linalg.solve(
        normalized_x.T @ normalized_x + float(alpha) * np.eye(normalized_x.shape[1]),
        normalized_x.T @ (y - mean_y),
    )
    return {"mean_x": mean_x, "scale_x": scale_x, "mean_y": mean_y, "coefficients": coefficients}


def predict(model: dict[str, np.ndarray], features: np.ndarray) -> np.ndarray:
    normalized_x = (np.asarray(features, dtype=np.float64) - model["mean_x"]) / model["scale_x"]
    return normalized_x @ model["coefficients"] + model["mean_y"]
