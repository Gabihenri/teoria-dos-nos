import unittest

from scripts.verify_carmi_cohen_g2_source_ports import load_fixture, validate_fixture


class CarmiCohenG2SourcePortTests(unittest.TestCase):
    def test_all_ports_are_accounted_for(self):
        self.assertEqual(validate_fixture(), [])

    def test_actual_and_claimed_endpoints_are_distinct_cube_states(self):
        data = load_fixture()
        actual = data['fixed_orientation_signs']['omega5']
        claimed = data['fixed_orientation_signs']['claimed_fixed_clasp_target']
        self.assertNotEqual(actual['clasps'], claimed['clasps'])
        self.assertEqual(actual['residual'], claimed['residual'])

    def test_orientation_reversal_is_not_silently_identified_with_cube_change(self):
        data = load_fixture()
        self.assertIn('not a coordinate change', data['drawn_final_component_orientation'])
        self.assertEqual(data['predicted_normalization']['jones_factor'], 'x^(12s)')


if __name__ == '__main__':
    unittest.main()
