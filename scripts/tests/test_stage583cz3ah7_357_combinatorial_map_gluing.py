import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_357_combinatorial_map_gluing.py"
SPEC = importlib.util.spec_from_file_location("ah7357_gluing", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def patches():
    left = {"edges": [], "rotations": {"L": ["l0", "l1"]},
            "boundary_darts": ["l0", "l1"], "crossings": {}, "over": {}}
    right = {"edges": [], "rotations": {"R": ["r0", "r1"]},
             "boundary_darts": ["r0", "r1"], "crossings": {}, "over": {}}
    return left, right


def test_gluing_pairs_all_boundary_darts_and_builds_closed_map():
    left, right = patches()
    result = M.glue_patches(left, right, [("l0","r0"),("l1","r1")])
    stats = result["validation"]
    assert stats["projection_components"] == 1
    assert stats["edges"] == 2
    assert stats["strand_components"] == 1
    assert stats["euler_boundary_lhs"] == 2


def test_gluing_preserves_all_vertices_and_darts():
    left, right = patches()
    result = M.glue_patches(left, right, [("l0","r0"),("l1","r1")])
    assert set(result["map"]["rotations"]) == {"L","R"}
    assert len(result["map"]["edges"]) == 2


def test_rejects_unmatched_boundary_dart():
    left, right = patches()
    with pytest.raises(ValueError, match="bijectively"):
        M.glue_patches(left, right, [("l0","r0")])


def test_rejects_same_side_boundary_pairing():
    left, right = patches()
    with pytest.raises(ValueError, match="bijectively"):
        M.glue_patches(left, right, [("l0","l1"),("r0","r1")])


def test_rejects_overlapping_dart_labels():
    left, right = patches()
    right["rotations"] = {"R": ["l0", "r1"]}
    right["boundary_darts"] = ["l0", "r1"]
    with pytest.raises(ValueError, match="labels must be disjoint"):
        M.glue_patches(left, right, [("l0","l0"),("l1","r1")])


def test_rejects_incorrect_boundary_declaration():
    left, right = patches()
    left["boundary_darts"] = ["l0"]
    with pytest.raises(ValueError, match="exactly the unpaired"):
        M.glue_patches(left, right, [("l0","r0")])


def test_rejects_nonplanar_rotation_system():
    # A single vertex with two loop edges in an interlaced rotation gives
    # a positive-genus rotation system rather than a planar embedding.
    edges = [("a","b"),("c","d")]
    rotations = {"v": ["a","c","b","d"]}
    crossings = {"v": [("a","b"),("c","d")]}
    over = {"v": ("a","b")}
    with pytest.raises(ValueError, match="planar boundary-cycle"):
        M.validate_closed_map(edges, rotations, crossings, over)


def test_scope_is_explicit():
    assert "does not infer patches" in M.verify()["scope"]
