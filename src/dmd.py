"""DMD reduced variables and reconstruction utilities."""

from __future__ import annotations

import numpy as np


def basis_matrix(eigenvalues: np.ndarray, times: np.ndarray) -> np.ndarray:
    columns = [np.ones_like(times, dtype=np.float64)]
    for value in np.asarray(eigenvalues, dtype=np.complex128).reshape(-1):
        exponential = np.exp(value * times)
        columns.extend((2.0 * exponential.real, -2.0 * exponential.imag))
    return np.column_stack(columns)


def fit_contributions(flow: np.ndarray, eigenvalues: np.ndarray, times: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Fit the mean and positive-frequency contribution fields by least squares."""
    basis = basis_matrix(eigenvalues, times)
    coefficients = np.asarray(flow, dtype=np.float64) @ np.linalg.pinv(basis, rcond=1.0e-8).T
    mean_contribution = coefficients[:, 0].astype(np.float32)
    contributions = np.empty((2 * len(eigenvalues), flow.shape[0]), dtype=np.float32)
    for index in range(len(eigenvalues)):
        contributions[2 * index] = coefficients[:, 1 + 2 * index]
        contributions[2 * index + 1] = coefficients[:, 2 + 2 * index]
    return mean_contribution, contributions


def temporal_factor_matrix(eigenvalues: np.ndarray, times: np.ndarray) -> np.ndarray:
    values: list[np.ndarray] = []
    for eigenvalue in np.asarray(eigenvalues, dtype=np.complex128).reshape(-1):
        exponential = np.exp(eigenvalue * np.asarray(times, dtype=np.float64))
        values.extend((exponential.real.astype(np.float32), exponential.imag.astype(np.float32)))
    return np.stack(values).astype(np.float32)


def reconstruct(mean_contribution: np.ndarray, contributions: np.ndarray, temporal_factors: np.ndarray) -> np.ndarray:
    """Reconstruct a real field sequence from explicit real-imaginary DMD terms."""
    factors = np.asarray(temporal_factors, dtype=np.float32)
    if factors.ndim != 2 or factors.shape[0] % 2:
        raise ValueError("Temporal factors must have shape (2K, time).")
    columns = [np.ones(factors.shape[1], dtype=np.float32)]
    for index in range(factors.shape[0] // 2):
        columns.extend((2.0 * factors[2 * index], -2.0 * factors[2 * index + 1]))
    coefficients = np.column_stack((mean_contribution, np.asarray(contributions).T))
    return (coefficients @ np.vstack(columns)).astype(np.float32)
