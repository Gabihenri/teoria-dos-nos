import unittest
from scripts.audit_relative_isotopy_obstructions import audit_relative_isotopy_obstructions
from scripts.tests.test_reidemeister_candidates import one_crossing, OrientedTangle, Crossing, OrientedArc

class TestRelativeIsotopyObstructionAudit(unittest.TestCase):
    def test_identical_diagram_passes_but_is_not_certified(self):
        tangle = one_crossing()
        report = audit_relative_isotopy_obstructions(tangle, tangle)
        self.assertTrue(report.passes_necessary_conditions)
        self.assertTrue(report.boundary_orientation_preserved)
        self.assertTrue(report.boundary_connectivity_preserved)
        self.assertTrue(report.closed_component_count_preserved)
        self.assertTrue(report.exact_diagram_encoding_isomorphic)
        self.assertFalse(report.conclusive_isotopy_certificate)

    def test_distinct_encoding_can_pass_boundary_filter_but_remains_inconclusive(self):
        initial = one_crossing()
        final = OrientedTangle(
            "two-crossings", ("N", "E", "S", "W"),
            (Crossing("c1", ("a", "b", "c", "d"), ("a", "c"), 1),
             Crossing("c2", ("e", "f", "g", "h"), ("e", "g"), -1)),
            (OrientedArc("n_to_c1", ("port", "N"), ("crossing", "a")),
             OrientedArc("c1_to_c2", ("crossing", "c"), ("crossing", "e")),
             OrientedArc("c2_to_s", ("crossing", "g"), ("port", "S")),
             OrientedArc("w_to_c1", ("port", "W"), ("crossing", "d")),
             OrientedArc("c1_to_c2_other", ("crossing", "b"), ("crossing", "h")),
             OrientedArc("c2_to_e", ("crossing", "f"), ("port", "E"))),
        )
        report = audit_relative_isotopy_obstructions(initial, final)
        self.assertTrue(report.passes_necessary_conditions, report.errors)
        self.assertFalse(report.exact_diagram_encoding_isomorphic)
        self.assertFalse(report.conclusive_isotopy_certificate)

    def test_invalid_input_is_rejected(self):
        tangle = one_crossing()
        invalid = type(tangle)(tangle.tangle_id, tangle.boundary_order, (), tangle.arcs)
        report = audit_relative_isotopy_obstructions(tangle, invalid)
        self.assertFalse(report.passes_necessary_conditions)
        self.assertTrue(report.errors)
        self.assertFalse(report.conclusive_isotopy_certificate)

if __name__ == "__main__":
    unittest.main()
