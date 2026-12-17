import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_148_88set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7148",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH7148Tests(unittest.TestCase):
    def test_eighty_seven_generator_star_exception(self):
        counts=[0]*87; counts[0]=87
        self.assertEqual(ah.generated_88sets_upper_bound(*counts),
                         sum(ah.C(87,r) for r in range(2,87))+1)

    def test_direct_eighty_eighth_set_generator(self):
        counts=[0]*86+[1]
        self.assertEqual(ah.generated_88sets_upper_bound(*counts),1)

    def test_star_exception_choose_87(self):
        self.assertEqual(ah.C(86,87),0); self.assertEqual(ah.C(87,87),1)
        counts=[7]+[0]*86
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7,*counts),ah.deficit(88,7))

    def test_small_parameter_grid(self):
        row=ah.audit_parameters(6,6)[0]
        self.assertEqual(row["parameter_vectors"],462)
        self.assertGreaterEqual(row["minimum_missing_1_to_88"],row["target_D88"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(88,260)-ah.deficit(87,260),
          -131921975837489615292270033919833668308270947861753534078105693349163)
        self.assertEqual(ah.deficit(88,261)-ah.deficit(87,261),
          1413747900472007916792555915336932694228521835077216565385553961513414)
        for m in range(261,272):
            self.assertGreaterEqual(ah.deficit(88,m),ah.deficit(87,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(261,266)],[
          3705346844116906355692674989850520100279110366480925585290085223458024827055531,
          7410693689647560611857357896493596115895153427190373005657387012301603615646661,
          14821387383800208876805718773949400045640772273682853412269930788916080502554159,
          29642774777866390389114902460145498997817530266202512190649573940709171893983385,
          59285549576264726049236734744784395808707031970078635113518572607172365565694371])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(260)

if __name__=="__main__":
    unittest.main()
