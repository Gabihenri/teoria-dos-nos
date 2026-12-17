import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_110_50set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7110",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7110Tests(unittest.TestCase):
    def test_forty_nine_generator_star_exception(self):
        counts=[0]*49
        counts[0]=49
        self.assertEqual(ah.generated_50sets_upper_bound(*counts),
                         sum(ah.C(49,r) for r in range(2,49))+1)

    def test_direct_fiftieth_set_generator(self):
        counts=[0]*48+[1]
        self.assertEqual(ah.generated_50sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_50"],rows[0]["target_D50"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(50,146)-ah.deficit(49,146),
                         -15221363787789275474227336212711078405)
        self.assertEqual(ah.deficit(50,147)-ah.deficit(49,147),
                         90044450008523347420841125610251236784)
        for m in range(147,158):
            self.assertGreaterEqual(ah.deficit(50,m),ah.deficit(49,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(147,152)],
          [178405215741419383457787509041712469204987175,
           356810521527288775438922438924550548661218043,
           713621343630655152026438088827150353498310203,
           1427243378474588144971683602922409872275948823,
           2854488139375731971780982056381038075110547375])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(146)

if __name__=="__main__":
    unittest.main()
