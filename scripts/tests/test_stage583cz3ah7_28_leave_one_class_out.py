import importlib.util, pathlib, unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_28_leave_one_class_out.py"
s=importlib.util.spec_from_file_location("ah728",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)

class AH728Tests(unittest.TestCase):
    # Regression suite: every deletion recomputes N_h and all word marginals; class-level near-boundary records are retained.
    def test_census_recomputes_all_marginals_after_deletion(self):
        classes=[
          {"profile_id":"A","exact_class_label":"A","multiplicity":2,"matrix":[[8,4],[2,6]]},
          {"profile_id":"B","exact_class_label":"B","multiplicity":1,"matrix":[[1,9],[9,1]]},
        ]
        words=["w0","w1"]
        selected,N,nw,rows=m.census(classes,words,0,omit="A")
        self.assertEqual(N,10)
        self.assertEqual(nw,[1,9])
        r=next(x["R"] for x in rows if x["profile_id"]=="B" and x["word"]=="w0")
        self.assertAlmostEqual(r,1.0)

    def test_baseline_and_leaveout_target_shares_are_recomputed(self):
        words=["11111111","other"]
        rows=[
          {"profile_id":"A","word":words[0],"R":1.01,"multiplicity":3,"distance_bits":0.014},
          {"profile_id":"B","word":words[1],"R":1.02,"multiplicity":1,"distance_bits":0.029},
        ]
        x=m.metrics(rows,words)
        self.assertEqual(x["by_word"][words[0]]["component_weighted_count"],3)
        self.assertEqual(x["by_word"][words[0]]["class_deduplicated_count"],1)
        self.assertAlmostEqual(x["target_weighted_share"],0.75)
        self.assertAlmostEqual(x["target_class_share"],0.5)

    def test_zero_and_undefined_are_not_near_boundary(self):
        rows=[
          {"word":"11111111","R":0.0,"multiplicity":5,"distance_bits":None},
          {"word":"11111111","R":None,"multiplicity":5,"distance_bits":None},
        ]
        x=m.metrics(rows,["11111111"])
        self.assertEqual(x["total_near_component_cells"],0)
        self.assertIsNone(x["target_weighted_share"])

    def test_tie_rank_is_deterministic_and_competition_rank_one(self):
        words=["11111111","b","c"]
        rows=[{"profile_id":w,"word":w,"R":1.0,"multiplicity":1,"distance_bits":0.0} for w in words]
        x=m.metrics(rows,words)
        self.assertEqual(x["target_weighted_rank"],1)
        self.assertEqual(x["target_class_rank"],1)

    def test_deletion_removes_class_completely(self):
        classes=[
          {"profile_id":"A","exact_class_label":"A","multiplicity":1,"matrix":[[1,1]]},
          {"profile_id":"B","exact_class_label":"B","multiplicity":1,"matrix":[[2,2]]},
        ]
        selected,N,nw,rows=m.census(classes,["11111111"],0,omit="A")
        self.assertEqual([x["profile_id"] for x in selected],["B"])
        self.assertEqual(N,2)
        self.assertEqual(len(rows),1)

if __name__=="__main__":unittest.main()
