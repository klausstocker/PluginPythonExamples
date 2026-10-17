"""Prüfe Orientierung, Normierung, Orthogonalität und entartete Flächen."""

import math
import unittest

import numpy as np

import answer


def correct(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> np.ndarray | None:
    """Berechne die Normale unabhängig über die Komponenten des Kreuzprodukts."""
    ux, uy, uz = b - a
    vx, vy, vz = c - a
    normal = np.array([uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx])
    length = math.sqrt(sum(float(component) ** 2 for component in normal))
    if length <= 1e-12:
        return None
    return normal / length


class Checker(unittest.TestCase):
    def assert_normal(self, a, b, c, expected):
        result = answer.surface_normal(np.array(a), np.array(b), np.array(c))
        self.assertIsInstance(result, np.ndarray)
        self.assertEqual(result.shape, (3,))
        np.testing.assert_allclose(result, expected, rtol=0.0, atol=1e-10)

    def test_coordinate_planes(self):
        for b, c, expected in [
            ((2.0, 0.0, 0.0), (0.0, 3.0, 0.0), (0.0, 0.0, 1.0)),
            ((0.0, 2.0, 0.0), (0.0, 0.0, 3.0), (1.0, 0.0, 0.0)),
            ((0.0, 0.0, 2.0), (3.0, 0.0, 0.0), (0.0, 1.0, 0.0)),
        ]:
            with self.subTest(b=b, c=c):
                self.assert_normal((0.0, 0.0, 0.0), b, c, expected)

    def test_vertex_order_changes_sign(self):
        self.assert_normal((2.0, 3.0, 4.0), (2.0, 6.0, 4.0),
                           (5.0, 3.0, 4.0), (0.0, 0.0, -1.0))

    def test_tilted_plane(self):
        component = 1.0 / math.sqrt(3.0)
        self.assert_normal((1.0, 0.0, 0.0), (0.0, 1.0, 0.0),
                           (0.0, 0.0, 1.0), (component, component, component))

    def test_general_configurations(self):
        for a, b, c in [
            ((-2.0, 3.0, 1.0), (4.0, 1.0, 5.0), (0.0, -3.0, 2.0)),
            ((1.5, -2.0, 4.0), (-3.0, 5.0, 2.0), (6.0, 1.0, -1.0)),
        ]:
            with self.subTest(a=a, b=b, c=c):
                self.assert_normal(a, b, c, correct(np.array(a), np.array(b), np.array(c)))

    def test_unit_length_and_orthogonality(self):
        a = np.array([-2.0, 1.0, 3.0])
        b = np.array([4.0, 5.0, 1.0])
        c = np.array([0.0, -3.0, 6.0])
        result = answer.surface_normal(a, b, c)
        self.assertIsNotNone(result)
        self.assertAlmostEqual(np.linalg.norm(result), 1.0)
        self.assertAlmostEqual(np.dot(result, b - a), 0.0)
        self.assertAlmostEqual(np.dot(result, c - a), 0.0)

    def test_translation_and_positive_scaling(self):
        a = np.array([0.0, 0.0, 0.0])
        b = np.array([2.0, 1.0, -1.0])
        c = np.array([-1.0, 3.0, 2.0])
        shift = np.array([4.0, -5.0, 6.0])
        expected = correct(a, b, c)
        self.assert_normal(3 * a + shift, 3 * b + shift, 3 * c + shift, expected)

    def test_degenerate_triangles_and_tolerance(self):
        for a, b, c in [
            ((1.0, 2.0, 3.0), (1.0, 2.0, 3.0), (4.0, 0.0, 2.0)),
            ((1.0, 2.0, 3.0), (2.0, 4.0, 6.0), (3.0, 6.0, 9.0)),
            ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
            ((0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (0.0, 1e-12, 0.0)),
        ]:
            with self.subTest(a=a, b=b, c=c):
                self.assertIsNone(answer.surface_normal(np.array(a), np.array(b), np.array(c)))
        self.assert_normal((0.0, 0.0, 0.0), (1.0, 0.0, 0.0),
                           (0.0, 2e-12, 0.0), (0.0, 0.0, 1.0))

    def test_inputs_are_unchanged(self):
        points = np.array([[1.0, 2.0, 3.0], [4.0, 1.0, 0.0], [-2.0, 5.0, 1.0]])
        original = points.copy()
        answer.surface_normal(*points)
        np.testing.assert_array_equal(points, original)

    def test_nonfinite_values(self):
        for index in range(9):
            for invalid in [math.nan, math.inf, -math.inf]:
                points = np.array([[0.0, 0.0, 0.0], [2.0, 0.0, 0.0], [0.0, 3.0, 0.0]])
                points.flat[index] = invalid
                with self.subTest(index=index, invalid=invalid):
                    self.assertIsNone(answer.surface_normal(*points))


if __name__ == "__main__":
    unittest.main()
