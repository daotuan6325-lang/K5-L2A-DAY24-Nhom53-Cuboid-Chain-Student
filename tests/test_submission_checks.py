"""Boundary checks for the team's submission rules (no VF data required)."""

import importlib.util
import unittest
from pathlib import Path

import numpy as np


CHECKS = Path(__file__).resolve().parents[1] / "ket-qua" / "checks.py"
spec = importlib.util.spec_from_file_location("submission_checks", CHECKS)
checks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checks)


class PointContext:
    def __init__(self, offset):
        self.offset = offset

    def ground_z(self, box):
        return 0.0

    def points_in_box(self, box):
        x, y = self.offset
        return np.array([[box["x"] + x + u, box["y"] + y + v, 1.0]
                         for u in np.linspace(-1.95, 1.95, 9)
                         for v in np.linspace(-0.98, 0.98, 9)])


class SubmissionRuleTest(unittest.TestCase):
    def test_center_flags_offset_over_30_cm_even_on_long_box(self):
        box = {"cls": "Car", "x": 10.0, "y": 0.0, "l": 4.0,
               "w": 2.0, "yaw": 0.0}
        self.assertEqual(checks.rule_center_offset(box, PointContext((0.45, 0))), ["E7"])
        self.assertEqual(checks.rule_center_offset(box, PointContext((0.25, 0))), [])

    def test_day_uses_near_and_far_limits(self):
        class Ground:
            def ground_z(self, box):
                return 0.0

        box = {"x": 10.0, "y": 0.0, "z": 1.16, "h": 1.8}
        self.assertEqual(checks.rule_day(box, Ground()), ["E2"])
        box["x"] = 40.0
        self.assertEqual(checks.rule_day(box, Ground()), [])

    def test_size_margin_only_checks_class_envelope(self):
        class SizeContext:
            def size_range(self, cls, tol):
                return tuple((lo * (1 - tol), hi * (1 + tol))
                             for lo, hi in checks.SIZES[cls])

        box = {"cls": "Car", "x": 10.0, "y": 0.0,
               "l": 5.4, "w": 2.0, "h": 1.8}
        # A class-range pass cannot certify a 5% error against an actual car.
        self.assertEqual(checks.rule_size(box, SizeContext()), [])
        box["l"] = 5.6
        self.assertEqual(checks.rule_size(box, SizeContext()), ["E3"])


if __name__ == "__main__":
    unittest.main()
