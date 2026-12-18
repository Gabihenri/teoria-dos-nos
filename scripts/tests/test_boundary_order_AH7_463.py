import copy
import json
import unittest
from scripts.verify_boundary_order_AH7_463 import FIXTURES, certify


class BoundaryOrderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = json.loads(FIXTURES.read_text(encoding="utf-8"))["cases"]

    def case(self, name):
        return copy.deepcopy(next(c for c in self.cases if c["name"] == name))

    def test_r3_preserves_marked_boundary(self):
        c = self.case("r3_boundary_preserved")
        self.assertTrue(certify(c["before"], c["after"])["certified"])

    def test_cyclic_shift_is_allowed(self):
        c = self.case("cyclic_shift_is_same_boundary_order")
        self.assertTrue(certify(c["before"], c["after"])["certified"])

    def test_changed_terminal_matching_is_rejected(self):
        c = self.case("changed_terminal_matching")
        r = certify(c["before"], c["after"])
        self.assertFalse(r["terminal_matching_preserved"])
        self.assertFalse(r["certified"])

    def test_reversed_boundary_orientation_is_rejected(self):
        c = self.case("reversed_boundary_orientation")
        r = certify(c["before"], c["after"])
        self.assertFalse(r["boundary_order_preserved"])
        self.assertFalse(r["certified"])

    def test_rejects_repeated_port(self):
        c = self.case("r3_boundary_preserved")
        c["before"]["ports"][1] = c["before"]["ports"][0]
        with self.assertRaisesRegex(ValueError, "unique"):
            certify(c["before"], c["after"])

    def test_rejects_unpaired_port(self):
        c = self.case("r3_boundary_preserved")
        c["before"]["strands"].pop()
        with self.assertRaisesRegex(ValueError, "every boundary port"):
            certify(c["before"], c["after"])

    def test_rejects_unknown_port(self):
        c = self.case("r3_boundary_preserved")
        c["before"]["strands"][0][0] = "outside"
        with self.assertRaisesRegex(ValueError, "outside"):
            certify(c["before"], c["after"])

    def test_rejects_duplicate_terminal_use(self):
        c = self.case("r3_boundary_preserved")
        c["before"]["strands"][1][0] = "a0"
        with self.assertRaisesRegex(ValueError, "exactly once"):
            certify(c["before"], c["after"])


if __name__ == "__main__":
    unittest.main()
