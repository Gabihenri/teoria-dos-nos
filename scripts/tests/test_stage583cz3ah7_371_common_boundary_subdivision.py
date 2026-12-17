import importlib.util
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "ah7371", ROOT / "verify_stage583cz3ah7_371_common_boundary_subdivision.py"
)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_square_and_triangle_use_minimal_common_subdivision():
    a = M.square_disk("a")
    b = M.triangle_disk("b")
    r = M.glue_with_common_subdivision(a, a["boundary_cycles"][0], b, b["boundary_cycles"][0])
    assert r["common_subdivision_length"] == 12
    assert r["subdivision_factors"] == {"A": 3, "B": 4}
    assert (r["vertices"], r["edges"], r["faces"], r["boundary_components"],
            r["euler_characteristic"], r["genus"]) == (12, 12, 2, 0, 2, 0)


def test_equal_lengths_need_no_subdivision():
    a = M.square_disk("a")
    b = M.square_disk("b")
    a2, ca, b2, cb, target = M.common_boundary_subdivision(
        a, a["boundary_cycles"][0], b, b["boundary_cycles"][0]
    )
    assert target == 4
    assert len(a2["edges"]) == 4
    assert len(b2["edges"]) == 4
    assert len(ca) == len(cb) == 4


def test_reversed_edge_reference_expands_in_reverse_order():
    a = M.square_disk("a")
    cycle = list(a["boundary_cycles"][0])
    cycle[0] = (cycle[0][0], -1)
    # The reversed single edge alone is not a closed cycle; test the walk
    # rewriting helper through a valid globally reversed boundary traversal.
    reversed_cycle = [(eid, -1) for eid, _ in reversed(a["boundary_cycles"][0])]
    a["boundary_cycles"][0] = reversed_cycle
    a["faces"][0] = reversed_cycle
    M.validate_surface(a)
    a2, ca = M.subdivide_selected_boundary(a, reversed_cycle, 8)
    assert len(ca) == 8
    first_edge = reversed_cycle[0][0]
    assert ca[0][0] == f"{first_edge}__subedge_1"
    assert ca[0][1] == -1
    assert ca[1][0] == f"{first_edge}__subedge_0"
    assert ca[1][1] == -1


def test_selected_cycle_must_be_declared():
    a = M.square_disk("a")
    with pytest.raises(ValueError, match="declared boundary"):
        M.subdivide_selected_boundary(a, [("missing", 1)] * 4, 12)


def test_target_must_be_multiple_of_boundary_length():
    a = M.square_disk("a")
    with pytest.raises(ValueError, match="positive multiple"):
        M.subdivide_selected_boundary(a, a["boundary_cycles"][0], 6)


def test_boundary_edge_identifier_collision_is_rejected():
    a = M.square_disk("a")
    old_edge = a["edges"].pop("ae1")
    a["edges"]["ae0__subedge_0"] = old_edge
    a["faces"] = [[("ae0__subedge_0" if eid == "ae1" else eid, sign)
                   for eid, sign in face] for face in a["faces"]]
    a["boundary_cycles"] = [[("ae0__subedge_0" if eid == "ae1" else eid, sign)
                             for eid, sign in cycle] for cycle in a["boundary_cycles"]]
    with pytest.raises(ValueError, match="edge identifier collision"):
        M.subdivide_selected_boundary(a, a["boundary_cycles"][0], 8)


def test_all_faces_and_boundary_cycles_remain_valid_after_subdivision():
    a = M.square_disk("a")
    a2, _ = M.subdivide_selected_boundary(a, a["boundary_cycles"][0], 12)
    assert len(a2["faces"][0]) == 12
    assert len(a2["boundary_cycles"][0]) == 12
    M.validate_surface(a2)
