import importlib.util
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "ah7376", ROOT / "verify_stage583cz3ah7_376_relative_collapse_to_ribbon_spine.py"
)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_disk_collapses_to_tree_spine():
    result = M.certify_relative_collapse(*M.disk_fixture())
    assert result["certificate_replayed"]
    assert result["spine"]["cycle_rank"] == 0
    assert result["relative_elementary_collapse"]


def test_annulus_collapses_to_loop_spine():
    result = M.certify_relative_collapse(*M.annulus_fixture())
    assert result["certificate_replayed"]
    assert result["spine"]["cycle_rank"] == 1
    assert result["relative_elementary_collapse"]


def test_spine_is_subcomplex_of_triangulation():
    data = M.THICKENING.triangulate_ribbon_patch(*M.annulus_fixture())
    vertices, edges = M.build_spine_subcomplex(*M.annulus_fixture(), data)
    assert vertices <= set(data["vertices"])
    assert edges <= set(data["edges"])


def test_collapse_sequence_is_nonempty():
    result = M.certify_relative_collapse(*M.disk_fixture())
    assert result["collapses"]["triangle_edge_pairs"] > 0
    assert result["collapses"]["edge_vertex_pairs"] >= 0


def test_loop_is_not_collapsed_away():
    result = M.certify_relative_collapse(*M.annulus_fixture())
    assert result["spine"]["cycle_rank"] == 1
    assert result["spine"]["edges"] >= result["spine"]["vertices"]


def test_invalid_ribbon_input_rejected():
    with pytest.raises(ValueError):
        M.certify_relative_collapse([("a",)], [("a", "a")])


def test_bouquet_with_two_loops_preserves_cycle_rank():
    result = M.certify_relative_collapse(*M.bouquet_fixture())
    assert result["certificate_replayed"]
    assert result["spine"]["cycle_rank"] == 2


def test_theta_graph_preserves_two_independent_cycles():
    result = M.certify_relative_collapse(*M.theta_fixture())
    assert result["certificate_replayed"]
    assert result["spine"]["cycle_rank"] == 2


def test_all_four_graph_families_pass_the_verifier():
    results = M.verify()
    assert set(results) == {"disk", "annulus", "bouquet_two_loops", "theta_graph"}
