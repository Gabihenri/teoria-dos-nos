import importlib.util
import pathlib
import unittest

SCRIPT=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_50_exact_row_dependencies.py"
SPEC=importlib.util.spec_from_file_location("ah750",SCRIPT)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH750Tests(unittest.TestCase):
    def test_exact_nullspace_known_relation(self):
        # Rows r1 and r2 are identical: (1,-1) spans the left nullspace.
        matrix=[[1,0,1],[1,0,1]]
        rank,basis=ah.exact_left_nullspace(matrix,3)
        self.assertEqual(rank,1)
        self.assertEqual(basis,[[1,-1]])
    def test_primitive_integer_normalization(self):
        from fractions import Fraction
        self.assertEqual(ah.primitive_integer([Fraction(1,2),Fraction(-3,2)]),[1,-3])
    def test_blocker_family_has_no_row_relation_when_identity_columns_exist(self):
        result=ah.analyze_family([["A"],["B"]],("A","B"))
        self.assertEqual(result["rank_over_Q"],2)
        self.assertEqual(result["left_nullity"],0)
    def test_dependency_annihilates_every_blocker(self):
        result=ah.analyze_family([["A","B"]],("A","B","C"))
        self.assertTrue(all(result["every_blocker_annihilated"]))
    def test_invalid_family_rejected(self):
        with self.assertRaises(ValueError): ah.normalize([])
        with self.assertRaises(ValueError): ah.normalize([["Z"]],("A","B"))

if __name__=="__main__": unittest.main()
