import importlib.util, pathlib, unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_141_81set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7141",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH7141Tests(unittest.TestCase):
    def test_eighty_generator_star_exception(self):
        counts=[0]*80
        counts[0]=80
        self.assertEqual(ah.generated_81sets_upper_bound(*counts),
                         sum(ah.C(80,r) for r in range(2,80))+1)

    def test_direct_eighty_first_set_generator(self):
        counts=[0]*79+[1]
        self.assertEqual(ah.generated_81sets_upper_bound(*counts),1)

    def test_star_exception_choose_80(self):
        self.assertEqual(ah.C(7,80),0)
        self.assertEqual(ah.C(80,80),1)
        counts=[7]+[0]*79
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7,*counts),ah.deficit(81,7))

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_81"],rows[0]["target_D81"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(81,239)-ah.deficit(80,239),
          -251512501146324460715397689410357767729515914646801356372345764)
        self.assertEqual(ah.deficit(81,240)-ah.deficit(80,240),
          2473638340732347555166317728228605208758094053013180607803899607)
        for m in range(240,251):
            self.assertGreaterEqual(ah.deficit(81,m),ah.deficit(80,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(240,245)],[
          1766847044657384237877340643511103362998862478514345786377497691504920416,
          3533694091788406816487028842188524454226330165786785625768175990813759159,
          7067388191500753657463749271306797471959191493306885239869496517783927464,
          14134776401077262723127453613553540079623638786342284598131787636614227306,
          28269552838306036262654817368986970430657789172141597433049164475321180328])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(239)

if __name__=="__main__":
    unittest.main()
