"""Prüfe die RRT-Reihenfolge, den TCP und die Gelenkgrenzen."""

import math
import unittest

import numpy as np

import answer


def rotation(angle_deg: float) -> np.ndarray:
    """Erzeuge eine homogene 2D-Rotationsmatrix für einen Winkel in Grad."""
    angle_rad = np.radians(angle_deg)
    return np.array([
        [np.cos(angle_rad), -np.sin(angle_rad), 0],
        [np.sin(angle_rad), np.cos(angle_rad), 0],
        [0, 0, 1],
    ])


def correct(r1: float, r2: float, d: float) -> tuple[float, float, float]:
    """Transformiere den lokalen TCP mit homogenen 3×3-Matrizen."""
    T0 = rotation(r1)
    T1 = rotation(r2)
    T2 = np.array([
        [1, 0, d],
        [0, 1, 0],
        [0, 0, 1],
    ])
    T = T0 @ T1 @ T2
    point_tcp = np.array([0, 1, 1])
    point_world = T @ point_tcp
    return float(point_world[0]), float(point_world[1]), r1 + r2


class Checker(unittest.TestCase):
    def assert_pose(self, joints, expected):
        pose = answer.forward_kinematics(*joints)
        self.assertIsInstance(pose, tuple)
        self.assertEqual(len(pose), 3)
        for actual, target in zip(pose, expected):
            self.assertAlmostEqual(actual, target)

    def test_axis_aligned_configurations(self):
        for joints, expected in [
            ((0.0, 0.0, 3.0), (3.0, 1.0, 0.0)),
            ((90.0, 0.0, 4.0), (-1.0, 4.0, 90.0)),
            ((180.0, 0.0, 2.0), (-2.0, -1.0, 180.0)),
            ((-90.0, 0.0, 5.0), (1.0, -5.0, -90.0)),
        ]:
            with self.subTest(joints=joints):
                self.assert_pose(joints, expected)

    def test_translation_order(self):
        # Diese Stellungen unterscheiden die Gelenkfolge von RTR.
        for joints, expected in [
            ((0.0, 90.0, 4.0), (-1.0, 4.0, 90.0)),
            ((90.0, -90.0, 4.0), (4.0, 1.0, 0.0)),
        ]:
            with self.subTest(joints=joints):
                self.assert_pose(joints, expected)

    def test_relative_joint_angle(self):
        self.assert_pose((45.0, -45.0, 3.0), (3.0, 1.0, 0.0))

    def test_general_configurations_against_homogeneous_transformations(self):
        for joints in [
            (23.0, 71.0, 2.4),
            (137.0, -49.0, 6.2),
            (-128.0, 212.0, 1.8),
            (-37.0, -83.0, 5.1),
        ]:
            with self.subTest(joints=joints):
                self.assert_pose(joints, correct(*joints))

    def test_extension_boundaries(self):
        for joints, expected in [
            ((0.0, 90.0, 0.0), (-1.0, 0.0, 90.0)),
            ((0.0, 90.0, 7.0), (-1.0, 7.0, 90.0)),
        ]:
            with self.subTest(joints=joints):
                self.assert_pose(joints, expected)

    def test_orientation_is_not_normalized(self):
        for joints, expected in [
            ((360.0, 90.0, 2.0), (-1.0, 2.0, 450.0)),
            ((-360.0, -90.0, 2.0), (1.0, -2.0, -450.0)),
        ]:
            with self.subTest(joints=joints):
                self.assert_pose(joints, expected)

    def test_invalid_extension(self):
        for d in [-0.01, 7.01]:
            with self.subTest(d=d):
                self.assertIsNone(answer.forward_kinematics(*(30.0, 60.0, d)))

    def test_nonfinite_joint_values(self):
        for index in range(3):
            for value in [math.nan, math.inf, -math.inf]:
                joints = [30.0, 60.0, 4.0]
                joints[index] = value
                with self.subTest(index=index, value=value):
                    self.assertIsNone(answer.forward_kinematics(*joints))


if __name__ == "__main__":
    unittest.main()
