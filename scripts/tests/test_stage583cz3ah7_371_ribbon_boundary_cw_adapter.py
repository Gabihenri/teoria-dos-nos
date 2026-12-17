import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_371_ribbon_boundary_cw_adapter.py"
SPEC = importlib.util.spec_from_file_location("ah7371", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_disk_boundary_becomes_one_polygonal_circle():
    r = M.extract_boundary_cw([("a",), ("b",)], [("a", "b")])
    assert r["component_count"] == 1
    c = r["boundary_components"][0]
    assert c["vertices_count"] == c["edges_count"] == 2
    assert c["euler_characteristic"] == 0


def test_annulus_boundary_becomes_two_polygonal_circles():
    r = M.extract_boundary_cw([("a", "b")], [("a", "b")])
    assert r["component_count"] == 2
    assert sorted(c["edges_count"] for c in r["boundary_components"]) == [1, 1]


def test_boundary_cells_partition_all_darts():
    r = M.extract_boundary_cw([("a", "b", "c", "d")],
                              [("a", "c"), ("b", "d")])
    flattened = [d for c in r["boundary_components"] for d in c["darts"]]
    assert len(flattened) == len(set(flattened)) == 4


def test_reverse_pairing_is_bijective_for_every_offset():
    r = M.extract_boundary_cw([("a",), ("b",)], [("a", "b")])
    c = r["boundary_components"][0]
    for offset in range(2):
        pairs = M.reverse_pairing(c, c, offset)
        assert len({p["left_dart"] for p in pairs}) == 2
        assert len({p["right_dart"] for p in pairs}) == 2


def test_reverse_pairing_rejects_unequal_subdivisions():
    r = M.extract_boundary_cw([("a",), ("b",)], [("a", "b")])
    s = M.extract_boundary_cw([("x", "y")], [("x", "y")])
    with pytest.raises(ValueError, match="common subdivision"):
        M.reverse_pairing(r["boundary_components"][0], s["boundary_components"][0])


def test_reverse_pairing_rejects_invalid_offset():
    r = M.extract_boundary_cw([("a",), ("b",)], [("a", "b")])
    c = r["boundary_components"][0]
    with pytest.raises(ValueError, match="cyclic offset"):
        M.reverse_pairing(c, c, 2)


def test_duplicate_dart_rejected():
    with pytest.raises(ValueError, match="exactly one edge"):
        M.extract_boundary_cw([("a", "b")], [("a", "b"), ("a", "c")])


def test_missing_dart_in_vertex_rotation_rejected():
    with pytest.raises(ValueError, match="cover all darts"):
        M.extract_boundary_cw([("a",)], [("a", "b")])
