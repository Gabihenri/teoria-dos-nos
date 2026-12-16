import importlib.util
import pathlib
import unittest

P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_24_component_word_sign_transitions.py"
s=importlib.util.spec_from_file_location("ah724",P)
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)

class AH724Tests(unittest.TestCase):
    def test_positive_negative_and_zero_signs(self):
        self.assertEqual(m.sign(0.25),"+")
        self.assertEqual(m.sign(-0.25),"-")
        self.assertEqual(m.sign(0.0),"0")

    def test_zero_tolerance_boundary(self):
        self.assertEqual(m.sign(0.9e-15),"0")
        self.assertEqual(m.sign(-0.9e-15),"0")
        self.assertEqual(m.sign(1.1e-15),"+")
        self.assertEqual(m.sign(-1.1e-15),"-")

    def test_both_reversal_directions(self):
        self.assertEqual(m.transition(-1e-6,2e-6),"->+")
        self.assertEqual(m.transition(3e-6,-4e-6),"+>-")

    def test_disappearance_is_not_reversal(self):
        self.assertEqual(m.transition(-1e-6,0.0),"->0")
        self.assertEqual(m.transition(1e-6,0.0),"+>0")
        self.assertNotIn(m.transition(-1e-6,0.0),("->+","+>-"))

    def test_nonfinite_terms_are_rejected(self):
        with self.assertRaises(ValueError):m.sign(float("nan"))
        with self.assertRaises(ValueError):m.sign(float("inf"))

    def test_reconciliation_tolerance(self):
        m.close(0.5,0.5+5e-13,"synthetic")
        with self.assertRaises(ValueError):m.close(0.5,0.5+2e-12,"synthetic")

if __name__=="__main__":unittest.main()
