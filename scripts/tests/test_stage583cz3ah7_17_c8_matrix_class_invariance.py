import importlib.util,pathlib,unittest
MODULE=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_17_c8_matrix_class_invariance.py"
SPEC=importlib.util.spec_from_file_location("ah717",MODULE)
ah717=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah717)

class C8ClassInvarianceTests(unittest.TestCase):
    def test_matrix_signature_canonical(self):
        item={"component_root":10,"C8_total":2,"cells":[[1,"4"],[0,"4"]]}
        p,h=ah717.matrix_signature(item)
        item2={"component_root":11,"C8_total":2,"cells":[[0,4],[1,4]]}
        p2,h2=ah717.matrix_signature(item2)
        self.assertEqual(p,p2);self.assertEqual(h,h2)

    def test_matrix_sum_mismatch_rejected(self):
        with self.assertRaises(ValueError):
            ah717.matrix_signature({"component_root":1,"C8_total":2,"cells":[[0,7]]})

    def test_prefix_selection(self):
        roots=[10,20,30,40]
        self.assertTrue(ah717.is_prefix([10,20],roots))
        self.assertTrue(ah717.is_prefix([20,10],roots))
        self.assertFalse(ah717.is_prefix([20,30],roots))

    def test_singleton_prefix(self):
        self.assertTrue(ah717.is_prefix([7],[7]))
        self.assertFalse(ah717.is_prefix([8],[7]))

if __name__=="__main__":unittest.main()
