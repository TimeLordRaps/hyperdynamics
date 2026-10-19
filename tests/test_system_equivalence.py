"""Whole-system transport and exact synchronized product, not one lucky path."""

import unittest

from hyperdynamics import (
    TransitionSystem,
    assert_system_isomorphism,
    coupled_product,
    paired_state,
    reachable,
)


class SystemEquivalenceTests(unittest.TestCase):
    def system(self):
        return TransitionSystem(
            frozenset({"base", "p", "a", "both"}),
            frozenset({
                ("base", "p"), ("base", "a"),
                ("p", "both"), ("a", "both"),
            }),
            tuple((name, "configuration") for name in ("base", "p", "a", "both")),
        )

    def test_bijective_transport_preserves_every_step_both_directions(self):
        source = self.system()
        mapping = tuple((name, "mirror:" + name) for name in source.states)
        target = TransitionSystem(
            frozenset(y for _, y in mapping),
            frozenset(("mirror:" + a, "mirror:" + b) for a, b in source.steps),
            tuple(("mirror:" + name, "configuration") for name in source.states),
        )
        self.assertTrue(assert_system_isomorphism(source, target, mapping))
        forged = TransitionSystem(
            target.states, target.steps | {("mirror:both", "mirror:base")}, target.kind_of
        )
        with self.assertRaisesRegex(ValueError, "step"):
            assert_system_isomorphism(source, forged, mapping)

    def test_one_supplied_path_does_not_establish_system_equivalence(self):
        source = self.system()
        target = TransitionSystem(
            source.states,
            source.steps - {("base", "a")},
            source.kind_of,
        )
        with self.assertRaisesRegex(ValueError, "step"):
            assert_system_isomorphism(source, target, tuple((x, x) for x in source.states))

    def test_product_rejects_incompatible_intermediate_boundary(self):
        system = self.system()
        exact = tuple((name, name) for name in system.states)
        product = coupled_product(system, system, exact, exact)
        self.assertIn(paired_state("base", "base"), product.states)
        self.assertNotIn(paired_state("p", "a"), product.states)
        self.assertNotIn(
            paired_state("p", "a"),
            reachable(product, paired_state("base", "base")),
        )

    def test_coarse_boundary_can_hide_structural_difference(self):
        system = self.system()
        coarse = (("base", "zero"), ("p", "one"), ("a", "one"), ("both", "two"))
        product = coupled_product(system, system, coarse, coarse)
        self.assertIn(paired_state("p", "a"), product.states)
        self.assertIn(
            paired_state("p", "a"),
            reachable(product, paired_state("base", "base")),
        )


if __name__ == "__main__":
    unittest.main()
