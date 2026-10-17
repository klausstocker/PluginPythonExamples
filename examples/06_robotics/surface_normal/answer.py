"""Einen orientierten Einheitsnormalenvektor einer Werkstückfläche berechnen."""

import numpy as np


MIN_CROSS_NORM = 1e-12


def surface_normal(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> np.ndarray | None:
    """Gib die Einheitsnormale gemäß AB × AC zurück, bei Entartung None."""
    if not all(np.all(np.isfinite(point)) for point in (a, b, c)):
        return None

    edge_ab = b - a
    edge_ac = c - a
    normal = np.cross(edge_ab, edge_ac)
    normal_length = np.linalg.norm(normal)
    if normal_length <= MIN_CROSS_NORM:
        return None
    return normal / normal_length


if __name__ == "__main__":
    result = surface_normal(
        np.array([1.0, 2.0, 3.0]),
        np.array([4.0, 2.0, 3.0]),
        np.array([1.0, 6.0, 3.0]),
    )
    if result is not None:
        print(f"Einheitsnormale: ({result[0]:.3f}, {result[1]:.3f}, {result[2]:.3f})")
