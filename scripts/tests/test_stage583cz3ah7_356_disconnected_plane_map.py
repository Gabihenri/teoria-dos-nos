import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_356_disconnected_plane_map.py"
SPEC = importlib.util.spec_from_file_location("ah7356_map", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def fixture():
    return ([(0,1),(2,3)], {0:[0,1],1:[2,3]}, {}, {})


def test_disconnected_map_boundary_cycle_relation():
    result = M.verify()["disconnected"]
    assert result["projection_components"] == 2
    assert result["face_boundary_cycles"] == 4
    assert result["euler_boundary_relation_lhs"] == 4


def test_connected_r2_map_boundary_cycle_relation():
    result = M.verify()["connected"]
    assert result["projection_components"] == 1
    assert result["face_boundary_cycles"] == 4
    assert result["euler_boundary_relation_lhs"] == 2


def test_preserves_two_strand_components_across_fixtures():
    result = M.verify()
    assert result["disconnected"]["strand_components"] == 2
    assert result["connected"]["strand_components"] == 2


def test_rejects_missing_dart_rotation():
    edges, rotations, crossings, over = fixture()
    with pytest.raises(ValueError, match="dart sets differ"):
        M.validate_map(edges, {0:[0,1]}, crossings, over)


def test_rejects_non_opposite_crossing_pairs():
    edges = [(0,4),(1,5),(2,6),(3,7)]
    rotations = {0:[0,1,2,3],1:[4,5,6,7]}
    crossings = {0:[(0,1),(2,3)],1:[(4,6),(5,7)]}
    over = {0:(0,1),1:(4,6)}
    with pytest.raises(ValueError, match="opposite"):
        M.validate_map(edges, rotations, crossings, over)


def test_rejects_invalid_over_strand():
    edges = [(0,4),(1,5),(2,6),(3,7)]
    rotations = {0:[0,1,2,3],1:[4,5,6,7]}
    crossings = {0:[(0,2),(1,3)],1:[(4,6),(5,7)]}
    over = {0:(0,1),1:(4,6)}
    with pytest.raises(ValueError, match="over-strand"):
        M.validate_map(edges, rotations, crossings, over)


def test_scope_distinguishes_boundary_cycles_from_regions():
    assert "not the number of complementary regions" in M.verify()["interpretation"]
