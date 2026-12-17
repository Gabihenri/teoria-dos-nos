import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_420_mst_cycle_profiles.py"
SPEC = importlib.util.spec_from_file_location("ah7420", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
RESULT = M.verify()


def test_both_minimum_trees_have_complete_fundamental_cycle_profiles():
    assert RESULT["vertices"] == 8
    assert RESULT["edges"] == 18
    assert RESULT["minimum_tree_cost"] == 15
    assert RESULT["minimum_tree_count"] == 2
    assert RESULT["same_mandatory_six_edges"]
    assert RESULT["all_profiles_have_11_fundamental_cycles"]


def test_each_profile_accounts_for_all_eleven_chords():
    for profile in RESULT["profiles"]:
        assert profile["chord_count"] == 11
        assert len(profile["tree_edges"]) == 7
        assert sum((
            profile["chords_cheaper_count"],
            profile["chords_equal_count"],
            profile["chords_costlier_count"],
        )) == 11
        assert profile["sum_fundamental_cycle_total_moves"] == (
            profile["sum_tree_routes_moves"] + profile["sum_chords_moves"]
        )
