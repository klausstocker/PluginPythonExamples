"""Einen Punkt in der Ebene um ein frei gewähltes Zentrum drehen."""

import math

import numpy as np


def rotate_about(
    point: np.ndarray, center: np.ndarray, angle_deg: float
) -> np.ndarray | None:
    """Gib den gedrehten 2D-Punkt zurück, bei nicht endlichen Eingaben None."""
    if not (np.all(np.isfinite(point)) and np.all(np.isfinite(center))
            and math.isfinite(angle_deg)):
        return None

    angle_rad = np.radians(angle_deg)
    rotation = np.array([
        [np.cos(angle_rad), -np.sin(angle_rad), 0],
        [np.sin(angle_rad), np.cos(angle_rad), 0],
        [0, 0, 1],
    ])
    to_origin = np.array([
        [1, 0, -center[0]],
        [0, 1, -center[1]],
        [0, 0, 1],
    ])
    to_center = np.array([
        [1, 0, center[0]],
        [0, 1, center[1]],
        [0, 0, 1],
    ])
    transformation = to_center @ rotation @ to_origin
    point_homogeneous = np.array([point[0], point[1], 1])
    return (transformation @ point_homogeneous)[:2]


if __name__ == "__main__":
    result = rotate_about(np.array([3.0, 2.0]), np.array([1.0, 2.0]), 90.0)
    if result is not None:
        print(f"Gedrehter Punkt: ({result[0]:.3f}, {result[1]:.3f}) mm")
