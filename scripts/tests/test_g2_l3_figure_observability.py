import unittest
from scripts.verify_g2_l3_figure_observability import load_data, verify


class TestG2L3FigureObservability(unittest.TestCase):
    def test_six_renderings_four_states(self):
        result = verify()
        self.assertEqual(result["renderings"], 6)
        self.assertEqual(result["unique_states"], 4)

    def test_repeated_transition_panels(self):
        self.assertEqual(verify()["repeated_panels"], ["P3", "P5"])

    def test_rejects_panel_count_drift(self):
        data = load_data()
        data["figure_layout"]["renderings"].pop()
        with self.assertRaises(AssertionError):
            verify(data)

    def test_rejects_wrong_state_sequence(self):
        data = load_data()
        data["figure_layout"]["renderings"][3]["role"] = "after_R2"
        with self.assertRaises(AssertionError):
            verify(data)

    def test_external_transcription_not_independent(self):
        data = load_data()
        data["external_transcription_comparison"]["independent_visual_confirmation"] = True
        with self.assertRaises(AssertionError):
            verify(data)

    def test_global_pd_remains_uncertified(self):
        data = load_data()
        data["epistemic_status"]["pd_code_certified"] = True
        with self.assertRaises(AssertionError):
            verify(data)


if __name__ == "__main__":
    unittest.main()
