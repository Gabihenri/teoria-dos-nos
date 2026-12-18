import json
import unittest
from pathlib import Path

from scripts.verify_g2_source_figure_observability import DATA, validate


class SourceFigureObservabilityTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(DATA.read_text(encoding="utf-8"))

    def test_source_panel_structure(self):
        validate(self.data)

    def test_rejects_false_pd_claim(self):
        self.data["visual_conclusions"]["source_figure_independently_transcribed_as_PD"] = True
        with self.assertRaises(AssertionError):
            validate(self.data)

    def test_rejects_wrong_repeated_panel(self):
        self.data["visual_conclusions"]["repeated_transition_inputs"][0] = "P3 repeats P1"
        with self.assertRaises(AssertionError):
            validate(self.data)

    def test_rejects_out_of_page_region(self):
        self.data["page46_panels"][0]["region"] = [0.9, 0.9, 0.5, 0.5]
        with self.assertRaises(AssertionError):
            validate(self.data)

    def test_rejects_global_inference_from_local_ports(self):
        self.data["page45_local_R3_patch"]["not_inferred"].remove("global crossing identities")
        with self.assertRaises(AssertionError):
            validate(self.data)


if __name__ == "__main__":
    unittest.main()
