import unittest

from verify_g1_controlled_state_partition import (
    ALL_STATES,
    classify,
    controlled_states,
    verify_partition,
)


class TestG1ControlledStatePartition(unittest.TestCase):
    def test_all_sixteen_states_partition_into_12_plus_4(self):
        result = verify_partition()
        self.assertEqual(result["total_sign_states"], 16)
        self.assertEqual(result["controlled_states"], 12)
        self.assertEqual(result["locked_states"], 4)

    def test_three_geometric_claim_classes_have_four_states_each(self):
        result = verify_partition()
        self.assertEqual(result["group_sizes"], {"I": 4, "II": 4, "III": 4})

    def test_classifier_covers_every_sign_state_once(self):
        labels = [classify(state) for state in ALL_STATES]
        self.assertEqual(len(labels), 16)
        self.assertEqual(labels.count("locked"), 4)
        self.assertEqual(len(controlled_states()), 12)


if __name__ == "__main__":
    unittest.main()
