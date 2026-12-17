import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_412_exchange_graph_cycle_basis.py"
SPEC = importlib.util.spec_from_file_location("ah7412", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_fundamental_cycles_have_expected_dimension_and_rank():
    result = M.verify()
    assert result["vertices"] == 8
    assert result["edges"] == 18
    assert result["spanning_tree_edges"] == 7
    assert result["fundamental_cycle_count"] == 11
    assert result["cycle_space_dimension"] == 11
    assert result["gf2_incidence_rank"] == 11
    assert result["basis_verified"]


def test_every_cycle_is_closed_and_simple():
    result = M.verify()
    for cycle in result["cycles"]:
        assert cycle["vertices"][0] == cycle["vertices"][-1]
        assert len(cycle["vertices"][:-1]) == len(set(cycle["vertices"][:-1]))
        assert cycle["length"] == len(cycle["edges"])
