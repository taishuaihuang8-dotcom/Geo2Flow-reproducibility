"""Five-channel geometry representation for the Geo2Flow demonstration."""

from __future__ import annotations

import math

import numpy as np


ANGLE_DEGREES = 4.0
EPS = 1.0e-12


def height_to_chord_from_stored_coordinate(vertex_f_y: float) -> float:
    """Recover the section height-to-chord ratio from the archived coordinate."""
    angle = math.radians(ANGLE_DEGREES)
    return float((vertex_f_y - 0.5 * math.sin(angle)) / (0.25 * math.cos(angle)))


def box_girder_vertices(height_to_chord: float) -> np.ndarray:
    """Return the rotated seven-vertex single-box-girder polygon."""
    h = float(height_to_chord)
    vertices = np.asarray(
        [(0.0, 0.5 * h), (-0.45, 0.5 * h - 0.009), (-0.5, 0.25 * h),
         (-0.35, -0.5 * h), (0.35, -0.5 * h), (0.5, 0.25 * h),
         (0.45, 0.5 * h - 0.009)],
        dtype=np.float64,
    )
    angle = math.radians(ANGLE_DEGREES)
    rotation = np.asarray(
        [[math.cos(angle), -math.sin(angle)], [math.sin(angle), math.cos(angle)]],
        dtype=np.float64,
    )
    return vertices @ rotation.T


def regular_grid(window: tuple[float, float, float, float], width: int, height: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Create cell-centred sampling points in a common reference window."""
    xmin, xmax, ymin, ymax = window
    x = np.linspace(xmin, xmax, width, endpoint=False) + (xmax - xmin) / width / 2.0
    y = np.linspace(ymin, ymax, height, endpoint=False) + (ymax - ymin) / height / 2.0
    xx, yy = np.meshgrid(x, y)
    return xx, yy, np.column_stack((xx.ravel(), yy.ravel()))


def points_inside_polygon(points: np.ndarray, polygon: np.ndarray) -> np.ndarray:
    x, y = points[:, 0], points[:, 1]
    inside = np.zeros(points.shape[0], dtype=bool)
    x_previous, y_previous = polygon[-1]
    for x_current, y_current in polygon:
        intersects = ((y_current > y) != (y_previous > y)) & (
            x < (x_previous - x_current) * (y - y_current) / (y_previous - y_current + 1.0e-300) + x_current
        )
        inside ^= intersects
        x_previous, y_previous = x_current, y_current
    return inside


def _segment_distance(points: np.ndarray, start: np.ndarray, end: np.ndarray) -> np.ndarray:
    direction = end - start
    denominator = float(np.dot(direction, direction))
    if denominator < EPS:
        return np.linalg.norm(points - start[None, :], axis=1)
    parameter = np.sum((points - start[None, :]) * direction[None, :], axis=1) / denominator
    projection = start[None, :] + np.clip(parameter, 0.0, 1.0)[:, None] * direction[None, :]
    return np.linalg.norm(points - projection, axis=1)


def boundary_distance(points: np.ndarray, polygon: np.ndarray) -> np.ndarray:
    distance = np.full(points.shape[0], np.inf, dtype=np.float64)
    for index in range(len(polygon)):
        distance = np.minimum(distance, _segment_distance(points, polygon[index], polygon[(index + 1) % len(polygon)]))
    return distance


def five_channel_geometry(vertex_f_y: float, window: tuple[float, float, float, float], width: int, height: int) -> tuple[np.ndarray, np.ndarray]:
    """Return flattened five-channel geometry and the corresponding fluid mask."""
    xx, yy, points = regular_grid(window, width, height)
    polygon = box_girder_vertices(height_to_chord_from_stored_coordinate(float(vertex_f_y)))
    solid_flat = points_inside_polygon(points, polygon)
    signed_distance = boundary_distance(points, polygon)
    signed_distance[solid_flat] *= -1.0
    fluid = (~solid_flat).reshape(height, width)
    x_channel = fluid / (1.0 + np.exp(-xx))
    y_channel = fluid * np.exp(-np.abs(yy))
    solid_channel = solid_flat.reshape(height, width).astype(np.float32)
    distance_channel = np.clip(signed_distance, -0.08, 0.08).reshape(height, width).astype(np.float32) / 0.08
    boundary_channel = np.exp(-np.abs(signed_distance) / 0.02).reshape(height, width).astype(np.float32)
    geometry = np.stack((x_channel.astype(np.float32), y_channel.astype(np.float32), solid_channel, distance_channel, boundary_channel))
    return geometry.reshape(-1).astype(np.float32), ~solid_flat
