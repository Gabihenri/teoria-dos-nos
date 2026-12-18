import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "verify_g2_template_readiness",
    ROOT / "scripts" / "verify_g2_template_readiness.py",
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class G2TemplateReadinessTests(unittest.TestCase):
    def setUp(self):
        path = ROOT / "fundamentals" / "g2-l3-two-r3-transcription-template.json"
        self.template = json.loads(path.read_text(encoding="utf-8"))

    def test_current_untranscribed_template_is_blocked(self):
        errors = MODULE.validate_template(self.template)
        self.assertTrue(errors)
        self.assertTrue(any("ports is missing" in error for error in errors))

    def test_duplicate_extreme_crossings_are_blocked(self):
        data = self.template
        data["shared_structure"]["right_extreme_crossing_id"] = "z_L"
        errors = MODULE.validate_template(data)
        self.assertTrue(any("must be distinct" in error for error in errors))

    def test_missing_local_move_is_blocked(self):
        data = self.template
        data["local_moves"] = data["local_moves"][:1]
        errors = MODULE.validate_template(data)
        self.assertTrue(any("exactly two local_moves" in error for error in errors))

    def test_missing_sign_parameter_is_blocked(self):
        data = self.template
        data["case"]["sign_parameter"] = None
        errors = MODULE.validate_template(data)
        self.assertTrue(any("sign_parameter" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
