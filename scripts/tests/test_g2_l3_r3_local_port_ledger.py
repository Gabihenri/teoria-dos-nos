import copy
import unittest
from scripts.verify_g2_l3_r3_local_port_ledger import load_data, verify


class TestG2L3R3LocalPortLedger(unittest.TestCase):
    def test_boundary_order(self):
        result = verify()
        self.assertEqual(result["local_ports"], ["2", "3", "4", "1"])

    def test_rejects_duplicate_port(self):
        data = load_data()
        data["local_disk_ports"][3]["label"] = "3"
        with self.assertRaises(AssertionError):
            verify(data)

    def test_rejects_wrong_cyclic_order(self):
        data = load_data()
        data["cyclic_order"]["clockwise_in_image"] = ["1", "2", "3", "4"]
        with self.assertRaises(AssertionError):
            verify(data)

    def test_r3_preserves_crossing_count(self):
        data = load_data()
        data["r3_patch"]["crossings_after"] = 4
        with self.assertRaises(AssertionError):
            verify(data)

    def test_does_not_promote_local_ports_to_global_shadow(self):
        data = load_data()
        data["global_L3_shadow"]["pd_code_assigned"] = True
        with self.assertRaises(AssertionError):
            verify(data)

    def test_unresolved_over_under_remains_unresolved(self):
        data = load_data()
        data["r3_patch"]["over_under_transcribed"] = True
        with self.assertRaises(AssertionError):
            verify(data)


if __name__ == "__main__":
    unittest.main()
