import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_392_spanning_tree_nielsen_basis.py"
SPEC = importlib.util.spec_from_file_location("ah7392", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_four_pants_two_spanning_trees_give_rank_five_bases():
    result = M.verify()["four_pants_two_cycle_graph_basis_change"]
    assert result["rank"] == 5
    assert result["tree_a_edges"] == result["vertices"] - 1
    assert result["tree_b_edges"] == result["vertices"] - 1
    assert result["tree_symmetric_difference"] > 0


def test_explicit_nielsen_substitutions_are_mutual_inverses():
    result = M.verify()["four_pants_two_cycle_graph_basis_change"]
    phi = {int(k): tuple(v) for k, v in result["source_to_target_nielsen_map"].items()}
    psi = {int(k): tuple(v) for k, v in result["target_to_source_inverse_map"].items()}
    for generator in range(1, result["rank"] + 1):
        assert M._substitute(phi[generator], psi) == (generator,)
        assert M._substitute(psi[generator], phi) == (generator,)


def test_tree_basis_rank_is_first_betti_number_of_connected_graph():
    result = M.verify()["four_pants_two_cycle_graph_basis_change"]
    assert result["rank"] == result["edges"] - result["vertices"] + 1 - result["faces"]


def test_free_reduction_and_inverse_are_consistent():
    word = (1, 2, -2, -1, 3)
    assert M._reduce(word) == (3,)
    assert M._reduce(M._inverse(word) + word) == ()
