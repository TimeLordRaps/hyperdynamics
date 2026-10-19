"""Individually legal paths need not agree at a declared shared boundary."""

import unittest

from hyperdynamics import TransitionSystem, couple_paths


LEFT = TransitionSystem(
    frozenset({"a0", "a1", "a2"}),
    frozenset({("a0", "a1"), ("a1", "a2")}),
    (("a0", "base-reality"), ("a1", "base-reality"), ("a2", "base-reality")),
)
RIGHT = TransitionSystem(
    frozenset({"b0", "b1", "b2"}),
    frozenset({("b0", "b1"), ("b1", "b2")}),
    (("b0", "areality"), ("b1", "areality"), ("b2", "areality")),
)
LPATH = ("a0", "a1", "a2")
RPATH = ("b0", "b1", "b2")
LBOUND = (("a0", "0"), ("a1", "1"), ("a2", "0"))


class CoupledPathsTests(unittest.TestCase):
    def test_compatible_joint_path(self):
        result = couple_paths(
            LEFT, RIGHT, LPATH, RPATH, LBOUND,
            (("b0", "0"), ("b1", "1"), ("b2", "0")),
        )
        self.assertEqual(result, tuple(zip(LPATH, RPATH)))

    def test_endpoint_agreement_hides_intermediate_conflict(self):
        with self.assertRaisesRegex(ValueError, "boundary disagreement"):
            couple_paths(
                LEFT, RIGHT, LPATH, RPATH, LBOUND,
                (("b0", "0"), ("b1", "0"), ("b2", "0")),
            )

    def test_individual_illegal_path_is_rejected_before_coupling(self):
        with self.assertRaisesRegex(ValueError, "undeclared step"):
            couple_paths(
                LEFT, RIGHT, ("a0", "a2"), ("b0", "b1"), LBOUND,
                (("b0", "0"), ("b1", "1"), ("b2", "0")),
            )

    def test_missing_boundary_and_unequal_schedule_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "boundary"):
            couple_paths(LEFT, RIGHT, LPATH, RPATH, LBOUND,
                         (("b0", "0"), ("b2", "0")))
        with self.assertRaisesRegex(ValueError, "same number"):
            couple_paths(LEFT, RIGHT, LPATH, RPATH[:2], LBOUND,
                         (("b0", "0"), ("b1", "1"), ("b2", "0")))


if __name__ == "__main__":
    unittest.main()
