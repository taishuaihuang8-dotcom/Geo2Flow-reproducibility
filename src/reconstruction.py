"""Shared fitting, prediction, reconstruction, and error helpers."""

from __future__ import annotations

import numpy as np

from . import pca, ridge


def predict_pca_target(features_train: np.ndarray, target_train: np.ndarray, features_test: np.ndarray, components: int = 8) -> np.ndarray:
    shape = np.asarray(target_train).shape[1:]
    target_model = pca.fit(np.asarray(target_train).reshape(len(target_train), -1), components)
    predicted_scores = ridge.predict(ridge.fit(features_train, pca.transform(target_model, np.asarray(target_train).reshape(len(target_train), -1))), features_test)
    return pca.inverse_transform(target_model, predicted_scores).reshape((len(features_test),) + shape).astype(np.float32)


def predict_temporal_target(features_train: np.ndarray, target_train: np.ndarray, features_test: np.ndarray, retained_frequencies: int = 8) -> np.ndarray:
    temporal_model = pca.fit_temporal(target_train, retained_frequencies)
    predicted_scores = ridge.predict(ridge.fit(features_train, pca.transform_temporal(temporal_model, target_train)), features_test)
    return pca.inverse_temporal(temporal_model, predicted_scores).astype(np.float32)


def masked_rmse(prediction: np.ndarray, reference: np.ndarray, mask: np.ndarray) -> float:
    valid = np.asarray(mask, dtype=bool)
    difference = np.asarray(prediction, dtype=np.float64) - np.asarray(reference, dtype=np.float64)
    return float(np.sqrt(np.mean(difference[valid] ** 2)))


def split_indices(case_count: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    permutation = np.random.default_rng(int(seed)).permutation(case_count)
    test_count = int(round(case_count * 0.2))
    return np.sort(permutation[test_count:]), np.sort(permutation[:test_count])
