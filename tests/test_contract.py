import unittest
from hyperdynamics import TransitionSystem, reachable, lift_path


def system():
    return TransitionSystem(frozenset({'r0','r1','a0','a1'}),
        frozenset({('r0','r1'), ('a0','a1')}),
        (('r0','base-reality'), ('r1','base-reality'), ('a0','areality'), ('a1','areality')))


class DynamicsTests(unittest.TestCase):
    def test_reachability_has_no_implicit_cross_kind_edge(self):
        self.assertEqual(reachable(system(), 'r0'), frozenset({'r0','r1'}))
        self.assertNotIn('a0', reachable(system(), 'r0'))

    def test_cycles_terminate_without_inventing_global_time(self):
        cyc = TransitionSystem(frozenset({'a','b'}), frozenset({('a','b'), ('b','a')}), (('a','areality'), ('b','areality')))
        self.assertEqual(reachable(cyc, 'a'), frozenset({'a','b'}))

    def test_lift_preserves_a_declared_step(self):
        model = system()
        self.assertEqual(lift_path(model, model, ('r0','r1'), (('r0','a0'), ('r1','a1'))), ('a0','a1'))

    def test_endpoint_agreement_does_not_imply_path_preservation(self):
        model = system()
        with self.assertRaises(ValueError):
            lift_path(model, model, ('r0','r1'), (('r0','a1'), ('r1','a0')))

    def test_missing_bridge_remains_error(self):
        with self.assertRaises(ValueError):
            lift_path(system(), system(), ('r0','r1'), (('r0','a0'),))

    def test_invalid_source_path_rejected(self):
        with self.assertRaises(ValueError):
            lift_path(system(), system(), ('r0','a0'), (('r0','a0'), ('a0','a1')))

    def test_duplicate_bridge_and_dangling_edges_rejected(self):
        with self.assertRaises(ValueError):
            lift_path(system(), system(), ('r0',), (('r0','a0'), ('r0','a1')))
        with self.assertRaises(ValueError):
            TransitionSystem(frozenset({'a'}), frozenset({('a','b')}), (('a','areality'),))

    def test_unknown_start_and_empty_path_rejected(self):
        with self.assertRaises(ValueError):
            reachable(system(), 'missing')
        with self.assertRaises(ValueError):
            lift_path(system(), system(), (), ())

    def test_explicit_cross_kind_step_allowed(self):
        model = TransitionSystem(frozenset({'r','a'}), frozenset({('r','a')}), (('r','base-reality'), ('a','areality')))
        self.assertEqual(reachable(model, 'r'), model.states)

    def test_incomplete_kind_assignment_rejected(self):
        with self.assertRaises(ValueError):
            TransitionSystem(frozenset({'r','a'}), frozenset(), (('r','base-reality'),))
