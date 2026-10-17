"""Prüfe Drehzentrum, Drehrichtung, Abstände und ungültige Eingaben."""

import math
import unittest

import numpy as np

import answer


def correct(point: np.ndarray, center: np.ndarray, angle_deg: float) -> np.ndarray:
    """Berechne den gedrehten Punkt unabhängig mit skalaren Gleichungen."""
    angle_rad = math.radians(angle_deg)
    relative_x = point[0] - center[0]
    relative_y = point[1] - center[1]
    return np.array([
        center[0] + relative_x * math.cos(angle_rad) - relative_y * math.sin(angle_rad),
        center[1] + relative_x * math.sin(angle_rad) + relative_y * math.cos(angle_rad),
    ])


class Checker(unittest.TestCase):
    def assert_point(self, point, center, angle_deg, expected):
        result = answer.rotate_about(np.array(point), np.array(center), angle_deg)
        self.assertIsInstance(result, np.ndarray)
        self.assertEqual(result.shape, (2,))
        np.testing.assert_allclose(result, expected, rtol=0.0, atol=1e-10)

    def test_quarter_turns(self):
        for angle, expected in [
            (90.0, (-2.0, 4.0)),
            (-90.0, (-2.0, -2.0)),
            (180.0, (-5.0, 1.0)),
        ]:
            with self.subTest(angle=angle):
                self.assert_point((1.0, 1.0), (-2.0, 1.0), angle, expected)

    def test_center_stays_fixed(self):
        for angle in [-127.0, 0.0, 63.5, 450.0]:
            with self.subTest(angle=angle):
                self.assert_point((-3.0, 4.0), (-3.0, 4.0), angle, (-3.0, 4.0))

    def test_zero_and_full_turns(self):
        for angle in [0.0, 360.0, -720.0]:
            with self.subTest(angle=angle):
                self.assert_point((4.0, -5.0), (2.0, 3.0), angle, (4.0, -5.0))

    def test_general_configurations(self):
        for point, center, angle in [
            ((-4.0, 2.0), (1.5, -3.0), 37.0),
            ((2.5, -6.0), (-2.0, 0.5), -123.0),
            ((5.0, 4.0), (0.0, 0.0), 61.0),
        ]:
            with self.subTest(point=point, center=center, angle=angle):
                self.assert_point(point, center, angle, correct(np.array(point), np.array(center), angle))

    def test_distance_to_center_is_preserved(self):
        point = np.array([-4.0, 7.0])
        center = np.array([2.0, -1.0])
        result = answer.rotate_about(point, center, 53.0)
        self.assertIsNotNone(result)
        self.assertAlmostEqual(np.linalg.norm(result - center), np.linalg.norm(point - center))

    def test_rotation_and_reverse(self):
        point = np.array([2.0, -5.0])
        center = np.array([-3.0, 4.0])
        rotated = answer.rotate_about(point, center, 73.0)
        self.assertIsNotNone(rotated)
        restored = answer.rotate_about(rotated, center, -73.0)
        np.testing.assert_allclose(restored, point, rtol=0.0, atol=1e-10)

    def test_inputs_are_unchanged(self):
        point = np.array([3.0, -2.0])
        center = np.array([-4.0, 1.0])
        answer.rotate_about(point, center, 90.0)
        np.testing.assert_array_equal(point, [3.0, -2.0])
        np.testing.assert_array_equal(center, [-4.0, 1.0])

    def test_nonfinite_values(self):
        for index in range(5):
            for invalid in [math.nan, math.inf, -math.inf]:
                values = [2.0, 3.0, -1.0, 4.0, 30.0]
                values[index] = invalid
                with self.subTest(index=index, invalid=invalid):
                    self.assertIsNone(answer.rotate_about(
                        np.array(values[:2]), np.array(values[2:4]), values[4]
                    ))


if __name__ == "__main__":
    unittest.main()
