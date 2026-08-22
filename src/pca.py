"""Principal-component and temporal DCT compression for Geo2Flow."""

from __future__ import annotations

import math

import numpy as np


EPS = 1.0e-12


def fit(features: np.ndarray, components: int) -> dict[str, np.ndarray]:
    values = np.asarray(features, dtype=np.float64)
    mean = values.mean(axis=0)
    scale = values.std(axis=0)
    scale[scale < EPS] = 1.0
    _, _, right = np.linalg.svd((values - mean) / scale, full_matrices=False)
    retained = max(1, min(int(components), right.shape[0], right.shape[1]))
    return {"mean": mean, "scale": scale, "components": right[:retained].copy()}


def transform(model: dict[str, np.ndarray], features: np.ndarray) -> np.ndarray:
    return ((np.asarray(features, dtype=np.float64) - model["mean"]) / model["scale"]) @ model["components"].T


def inverse_transform(model: dict[str, np.ndarray], scores: np.ndarray) -> np.ndarray:
    return (np.asarray(scores, dtype=np.float64) @ model["components"]) * model["scale"] + model["mean"]


def dct_basis(length: int) -> np.ndarray:
    index = np.arange(length, dtype=np.float64)
    frequency = np.arange(length, dtype=np.float64)[:, None]
    basis = np.cos(np.pi / float(length) * (index + 0.5) * frequency)
    basis[0] *= math.sqrt(1.0 / float(length))
    if length > 1:
        basis[1:] *= math.sqrt(2.0 / float(length))
    return basis


def fit_temporal(targets: np.ndarray, retained_frequencies: int) -> dict[str, np.ndarray | tuple[int, ...]]:
    values = np.asarray(targets, dtype=np.float64)
    original_shape = tuple(values.shape[1:])
    if len(original_shape) < 2:
        raise ValueError("Temporal compression requires a channel-by-time target.")
    channels, time_count = int(np.prod(original_shape[:-1])), int(original_shape[-1])
    basis = dct_basis(time_count)
    coefficient = np.einsum("nct,kt->nck", values.reshape(values.shape[0], channels, time_count), basis, optimize=True)
    energy = np.mean(coefficient * coefficient, axis=(0, 1))
    selected = np.argsort(energy)[::-1][:max(1, min(int(retained_frequencies), time_count))].astype(np.int32)
    return {"original_shape": original_shape, "basis": basis, "selected": selected, "channels": np.asarray([channels], dtype=np.int32)}


def transform_temporal(model: dict[str, np.ndarray | tuple[int, ...]], targets: np.ndarray) -> np.ndarray:
    original_shape = tuple(model["original_shape"])  # type: ignore[arg-type]
    channels = int(np.asarray(model["channels"])[0])
    basis = np.asarray(model["basis"], dtype=np.float64)
    selected = np.asarray(model["selected"], dtype=np.int32)
    coefficient = np.einsum("nct,kt->nck", np.asarray(targets, dtype=np.float64).reshape(len(targets), channels, original_shape[-1]), basis, optimize=True)
    return coefficient[:, :, selected].reshape(len(targets), -1)


def inverse_temporal(model: dict[str, np.ndarray | tuple[int, ...]], scores: np.ndarray) -> np.ndarray:
    original_shape = tuple(model["original_shape"])  # type: ignore[arg-type]
    channels = int(np.asarray(model["channels"])[0])
    basis = np.asarray(model["basis"], dtype=np.float64)
    selected = np.asarray(model["selected"], dtype=np.int32)
    coefficient = np.zeros((len(scores), channels, original_shape[-1]), dtype=np.float64)
    coefficient[:, :, selected] = np.asarray(scores, dtype=np.float64).reshape(len(scores), channels, len(selected))
    return np.einsum("nck,kt->nct", coefficient, basis, optimize=True).reshape((len(scores),) + original_shape)
