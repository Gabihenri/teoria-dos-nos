import copy
import json
import unittest
from scripts.verify_g2_reconstruction_template_AH7_460 import DATA, validate

class ReconstructionProtocolTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(DATA.read_text(encoding="utf-8"))

    def test_empty_template_is_valid(self):
        self.assertTrue(validate(self.data))

    def test_rejects_duplicate_ports_between_crossings(self):
        d = copy.deepcopy(self.data)
        base = {"cyclic_ports":["a","b","c","d"],"over_pair":None,"under_pair":None,"evidence_status":"unreadable","confidence":0.0}
        d["crossings"] = [dict(base,id="x1"),dict(base,id="x2")]
        with self.assertRaises(AssertionError): validate(d)

    def test_rejects_non_opposite_over_pair(self):
        d = copy.deepcopy(self.data)
        d["crossings"] = [{"id":"x","cyclic_ports":["a","b","c","d"],"over_pair":["a","b"],"under_pair":["c","d"],"evidence_status":"observed","confidence":1.0}]
        with self.assertRaises(AssertionError): validate(d)

    def test_accepts_complementary_opposite_pairs(self):
        d = copy.deepcopy(self.data)
        d["crossings"] = [{"id":"x","cyclic_ports":["a","b","c","d"],"over_pair":["a","c"],"under_pair":["b","d"],"evidence_status":"observed","confidence":1.0}]
        self.assertTrue(validate(d))

    def test_rejects_over_under_not_complementary(self):
        d = copy.deepcopy(self.data)
        d["crossings"] = [{"id":"x","cyclic_ports":["a","b","c","d"],"over_pair":["a","c"],"under_pair":["a","c"],"evidence_status":"observed","confidence":1.0}]
        with self.assertRaises(AssertionError): validate(d)

    def test_rejects_port_used_twice(self):
        d = copy.deepcopy(self.data)
        d["edges"] = [{"id":"e1","ends":["p1","p2"]},{"id":"e2","ends":["p1","p3"]}]
        with self.assertRaises(AssertionError): validate(d)

    def test_rejects_external_ledger_as_source(self):
        d = copy.deepcopy(self.data)
        d["external_comparison"]["external_ledger_used_to_fill_missing_data"] = True
        with self.assertRaises(AssertionError): validate(d)

    def test_rejects_frozen_flag_with_incomplete_status(self):
        d = copy.deepcopy(self.data)
        d["independent_transcription_frozen"] = True
        with self.assertRaises(AssertionError): validate(d)

if __name__ == "__main__":
    unittest.main()
