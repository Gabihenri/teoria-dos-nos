import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_414_rooted_nielsen_transport_atlas.py"
SPEC = importlib.util.spec_from_file_location("ah7414", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
RESULT = M.verify()


def test_rooted_transport_atlas_covers_all_tree_bases_and_edges():
    assert RESULT["vertices"] == 8
    assert RESULT["undirected_edges"] == 18
    assert RESULT["rooted_spanning_tree_edges"] == 7
    assert RESULT["non_tree_edges"] == 11
    assert RESULT["rooted_transports_verified"] == 8
    assert RESULT["directed_edge_compatibility_checks"] == 18


def test_every_edge_agrees_with_the_rooted_transport_atlas():
    assert RESULT["all_rooted_transports_reach_canonical_bases"]
    assert RESULT["all_edges_agree_with_rooted_atlas"]
    assert all(
        edge["direct_edge_matches_rooted_atlas"]
        for edge in RESULT["edge_comparisons"]
    )


def test_rooted_paths_have_consistent_endpoints_and_move_counts():
    for item in RESULT["rooted_paths"]:
        assert item["vertices"][0] == RESULT["root_tree_index"]
        assert item["vertices"][-1] == item["tree_index"]
        assert item["move_count"] == len(item["path"])
        assert len(item["basis_words"]) == 5
