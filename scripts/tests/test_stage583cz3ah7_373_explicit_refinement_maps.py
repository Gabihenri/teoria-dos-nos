import importlib.util
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "ah7373", ROOT / "verify_stage583cz3ah7_373_explicit_refinement_maps.py"
)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_identity_subdivision_map_respects_all_cells():
    base = M.square_disk("a")
    cert = M.certify_refinement_map(base, base["boundary_cycles"][0], 12)
    assert cert["delta_vertices"] == cert["delta_edges"] == 8
    assert cert["delta_euler"] == 0
    assert cert["edge_map"]["ae0"] == ["ae0__subedge_0", "ae0__subedge_1", "ae0__subedge_2"]
    assert cert["face_map"] == cert["target"]["faces"]
    assert cert["boundary_map"] == cert["target"]["boundary_cycles"]


def test_negative_boundary_orientation_is_respected():
    base = M.square_disk("a")
    reversed_cycle = [(eid, -1) for eid, _ in reversed(base["boundary_cycles"][0])]
    base["boundary_cycles"] = [reversed_cycle]
    cert = M.certify_refinement_map(base, reversed_cycle, 12)
    assert cert["boundary_map"][0] == cert["target"]["boundary_cycles"][0]
    assert cert["boundary_map"][0][0] == ("ae3__subedge_2", -1)


@pytest.mark.parametrize(("a", "b", "common"), [(12, 24, 24), (12, 36, 36), (24, 60, 120)])
def test_two_refinements_map_to_same_common_refinement(a, b, common):
    base = M.square_disk("a")
    result = M.certify_common_refinement_maps(base, base["boundary_cycles"][0], a, b)
    assert result["common_length"] == common
    assert result["map_a"]["faces_agree"]
    assert result["map_b"]["faces_agree"]
    assert result["map_a"]["boundaries_agree"]
    assert result["map_b"]["boundaries_agree"]


def test_common_refinement_maps_preserve_nonselected_cells():
    base = M.square_disk("a")
    result = M.certify_common_refinement_maps(base, base["boundary_cycles"][0], 12, 24)
    assert result["map_a"]["edge_map"]["ae0__subedge_0"] == [
        "ae0__subedge_0", "ae0__subedge_1"
    ]


@pytest.mark.parametrize("bad", [3, 5, 10, 13, 0, -12])
def test_invalid_refinement_lengths_rejected(bad):
    base = M.square_disk("a")
    with pytest.raises(ValueError, match="multiples"):
        M.certify_common_refinement_maps(base, base["boundary_cycles"][0], bad, 24)


def test_map_checks_face_continuity():
    base = M.square_disk("a")
    base["faces"][0] = [("ae0", 1), ("ae1", 1), ("ae2", -1), ("ae3", -1)]
    with pytest.raises(ValueError, match="endpoint-contiguous"):
        M.certify_refinement_map(base, base["boundary_cycles"][0], 12)
