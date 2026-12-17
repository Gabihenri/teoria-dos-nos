import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_147_87set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7147",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH7147Tests(unittest.TestCase):
    def test_eighty_six_generator_star_exception(self):
        counts=[0]*86; counts[0]=86
        self.assertEqual(ah.generated_87sets_upper_bound(*counts),
                         sum(ah.C(86,r) for r in range(2,86))+1)

    def test_direct_eighty_seventh_set_generator(self):
        counts=[0]*85+[1]
        self.assertEqual(ah.generated_87sets_upper_bound(*counts),1)

    def test_star_exception_choose_86(self):
        self.assertEqual(ah.C(85,86),0); self.assertEqual(ah.C(86,86),1)
        counts=[7]+[0]*85
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7,*counts),ah.deficit(87,7))

    def test_small_parameter_grid(self):
        row=ah.audit_parameters(6,6)[0]
        self.assertEqual(row["parameter_vectors"],462)
        self.assertGreaterEqual(row["minimum_missing_1_to_87"],row["target_D87"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(87,257)-ah.deficit(86,257),
          -20081765027669431003903786972995145145505901269429977679507858302920)
        self.assertEqual(ah.deficit(87,258)-ah.deficit(86,258),
          212679340522680466095042730458331646839819305645579373391007406462703)
        for m in range(258,269):
            self.assertGreaterEqual(ah.deficit(87,m),ah.deficit(86,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(258,263)],[
          463168355222232989314712873699025951735497456149054746986852255593976704464420,
          926336710657145319152106213493094633929326559137928799619283884578960815413215,
          1852673421992492189927592687279125033179638349086327318714165844689959566842134,
          3705346845530654256164682906643076015616043060709447420367301788843578788568945,
          7410693694152648264948360877455803929745618846492480406612543776614476886885228])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(257)

if __name__=="__main__":
    unittest.main()
