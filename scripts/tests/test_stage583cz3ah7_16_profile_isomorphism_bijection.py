import importlib.util,pathlib,unittest
MODULE=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_16_profile_isomorphism_bijection.py"
SPEC=importlib.util.spec_from_file_location("ah716",MODULE)
ah716=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah716)

def profile(pid,root,rows,cols,edges,mult):
    return {"profile_id":pid,"signature_sha256":pid*4,
      "signature":{"rows":rows,"columns":cols,"edges":edges},"multiplicity":mult,
      "roots":list(range(root,root+mult))}

class ProfileIsomorphismBijectionTests(unittest.TestCase):
    def test_signature_hash_stable(self):
        a={"rows":1,"columns":2,"edges":2,"row_degree_histogram":[[2,1]],
          "column_degree_histogram":[[1,2]],"coefficient_histogram":[1,1,0,0]}
        self.assertEqual(ah716.signature_hash(ah716.signature(a)),ah716.signature_hash(ah716.signature(dict(a))))

    def test_repeated_and_singleton_bijection(self):
        groups={
          "a":profile("a",100,2,3,4,4),
          "b":profile("b",200,3,4,5,2),
          "c":profile("c",300,5,6,7,1),
          "d":profile("d",400,6,7,8,1)}
        cohorts=[[1,2,3,4,3],[2,3,4,2,1]]
        repeated,singletons=ah716.map_profiles_to_cohorts(groups,cohorts)
        self.assertEqual(len(repeated),2);self.assertEqual(len(singletons),2)
        self.assertEqual({x["profile_id"] for x in repeated},{"a","b"})
        self.assertEqual({x["cohort"] for x in repeated},{1,2})
        self.assertEqual({x["profile_id"] for x in singletons},{"c","d"})

    def test_duplicate_or_missing_cohort_rejected(self):
        groups={"a":profile("a",100,2,3,4,4)}
        with self.assertRaises(ValueError):
            ah716.map_profiles_to_cohorts(groups,[[1,2,3,4,3],[2,2,3,4,3]])
        with self.assertRaises(ValueError):
            ah716.map_profiles_to_cohorts(groups,[[1,9,9,4,3]])

    def test_singleton_requires_one_root(self):
        groups={"a":profile("a",100,2,3,4,1)}
        groups["a"]["roots"]=[100,101]
        with self.assertRaises(ValueError):
            ah716.map_profiles_to_cohorts(groups,[])

if __name__=="__main__":unittest.main()
