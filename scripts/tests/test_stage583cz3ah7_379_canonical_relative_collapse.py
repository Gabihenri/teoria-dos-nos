import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "ah7379", ROOT / "verify_stage583cz3ah7_379_canonical_relative_collapse.py"
)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


class CanonicalCollapseTests(unittest.TestCase):
    def test_all_fixtures_have_replayed_canonical_collapse(self):
        report = M.verify()
        self.assertEqual(report["fixtures_tested"], 7)
        self.assertEqual(set(report["results"]), set(M.fixtures()))

    def test_torus_fixture_has_genus_one(self):
        result = M.canonical_relative_collapse(*M.fixtures()["genus_one_torus_with_one_boundary"])
        self.assertEqual(result["input"]["genus"], 1)
        self.assertEqual(result["input"]["boundary_components"], 1)

    def test_high_valence_vertex(self):
        result = M.canonical_relative_collapse(*M.fixtures()["high_valence_tree"])
        self.assertEqual(result["spine"]["cycle_rank"], 0)

    def test_three_loop_bouquet(self):
        result = M.canonical_relative_collapse(*M.fixtures()["bouquet_three_loops"])
        self.assertEqual(result["spine"]["cycle_rank"], 3)

    def test_no_target_spine_cell_is_removed(self):
        for fixture in M.fixtures().values():
            result = M.canonical_relative_collapse(*fixture)
            self.assertTrue(result["canonical_schedule"])
            self.assertTrue(result["certificate_replayed"])


if __name__ == "__main__":
    unittest.main()
