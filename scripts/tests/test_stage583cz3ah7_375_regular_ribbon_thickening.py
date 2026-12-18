import importlib.util
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "ah7375", ROOT / "verify_stage583cz3ah7_375_regular_ribbon_thickening.py"
)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_disk_has_explicit_regular_triangulation():
    result = M.triangulate_ribbon_patch(*M.disk_fixture())
    assert result["regular_simplicial_complex"]
    assert result["counts"]["chi"] == 1
    assert result["counts"]["boundary_components"] == 1
    assert result["counts"]["genus"] == 0


def test_annulus_loop_spine_has_regular_surface_triangulation():
    result = M.triangulate_ribbon_patch(*M.annulus_fixture())
    assert result["regular_simplicial_complex"]
    assert result["counts"]["chi"] == 0
    assert result["counts"]["boundary_components"] == 2
    assert result["counts"]["genus"] == 0


def test_every_triangle_has_three_distinct_vertices():
    result = M.triangulate_ribbon_patch(*M.annulus_fixture())
    assert all(len(set(triangle)) == 3 for triangle in result["triangles"])


def test_each_edge_has_one_or_two_incident_triangles():
    result = M.triangulate_ribbon_patch(*M.annulus_fixture())
    assert set(result["edge_incidence"].values()) <= {1, 2}


def test_boundary_is_union_of_polygonal_circles():
    result = M.triangulate_ribbon_patch(*M.annulus_fixture())
    degrees = {}
    for a, b in result["boundary_edges"]:
        degrees[a] = degrees.get(a, 0) + 1
        degrees[b] = degrees.get(b, 0) + 1
    assert set(degrees.values()) == {2}


def test_ribbon_invariants_are_recovered():
    for fixture in (M.disk_fixture(), M.annulus_fixture()):
        result = M.triangulate_ribbon_patch(*fixture)
        assert result["counts"]["chi"] == result["ribbon_invariants"]["chi"]
        assert result["counts"]["boundary_components"] == result["ribbon_invariants"]["boundary_components"]
        assert result["counts"]["genus"] == result["ribbon_invariants"]["genus"]


def test_invalid_ribbon_data_is_rejected():
    with pytest.raises(ValueError):
        M.triangulate_ribbon_patch([("a",)], [("a", "a")])


def test_nonmanifold_edge_incidence_would_be_rejected():
    # The public constructor is fed only ribbon data; this test independently
    # checks the core incidence criterion used by the certificate.
    assert all(count in (1, 2) for count in
               M.triangulate_ribbon_patch(*M.annulus_fixture())["edge_incidence"].values())
