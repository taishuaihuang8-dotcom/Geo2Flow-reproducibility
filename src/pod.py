"""POD reduced variables and reconstruction utilities."""

from __future__ import annotations

import numpy as np


def fit(flow: np.ndarray, modes: int = 8) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Fit mean field, temporal coefficients, and spatial modes by snapshot POD."""
    mean = np.asarray(flow, dtype=np.float32).mean(axis=1)
    centered = np.asarray(flow - mean[:, None], dtype=np.float64)
    left, singular_values, right = np.linalg.svd(centered.T, full_matrices=False)
    coefficients = (left[:, :modes] * singular_values[:modes]).T.astype(np.float32)
    spatial_modes = right[:modes].astype(np.float32)
    for index in range(modes):
        dominant = int(np.argmax(np.abs(spatial_modes[index])))
        if spatial_modes[index, dominant] < 0:
            spatial_modes[index] *= -1.0
            coefficients[index] *= -1.0
    return mean, coefficients, spatial_modes


def reconstruct(mean: np.ndarray, coefficients: np.ndarray, spatial_modes: np.ndarray) -> np.ndarray:
    return (np.asarray(mean)[:, None] + np.asarray(spatial_modes).T @ np.asarray(coefficients)).astype(np.float32)
