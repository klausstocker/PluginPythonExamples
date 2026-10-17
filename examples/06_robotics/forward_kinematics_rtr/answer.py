"""Vorwärtskinematik des planaren RTR-Roboters aus dem Robotik-Skript."""

import math

import numpy as np


TCP_OFFSET_MM = 1.0
MAX_EXTENSION_MM = 7.0


def rotation(angle_deg: float) -> np.ndarray:
    """Erzeuge eine homogene 2D-Rotationsmatrix für einen Winkel in Grad."""
    angle_rad = np.radians(angle_deg)
    return np.array([
        [np.cos(angle_rad), -np.sin(angle_rad), 0],
        [np.sin(angle_rad), np.cos(angle_rad), 0],
        [0, 0, 1],
    ])


def forward_kinematics(
    r1: float, d: float, r2: float
) -> tuple[float, float, float] | None:
    """Gib (x, y, phi) in mm und Grad zurück, bei ungültigen Werten None."""
    if not all(math.isfinite(value) for value in (r1, d, r2)):
        return None
    if not 0.0 <= d <= MAX_EXTENSION_MM:
        return None

    T0 = rotation(r1)
    T1 = np.array([
        [1, 0, d],
        [0, 1, 0],
        [0, 0, 1],
    ])
    T2 = rotation(r2)
    T = T0 @ T1 @ T2

    # Der TCP liegt entlang der lokalen positiven y-Achse des Greifers.
    point_tcp = np.array([0, TCP_OFFSET_MM, 1])
    point_world = T @ point_tcp
    return float(point_world[0]), float(point_world[1]), r1 + r2


if __name__ == "__main__":
    pose = forward_kinematics(31.476839350, 5.745432969, 58.523160650)
    if pose is not None:
        x, y, phi = pose
        print(f"TCP: x = {x:.3f} mm, y = {y:.3f} mm")
        print(f"Greiferorientierung: phi = {phi:.3f}°")
