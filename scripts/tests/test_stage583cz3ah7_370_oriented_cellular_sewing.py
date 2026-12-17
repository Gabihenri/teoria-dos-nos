import importlib.util
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "ah7370", ROOT / "verify_stage583cz3ah7_370_oriented_cellular_sewing.py"
)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def square(prefix):
    return M.square_disk(prefix)


def reverse_stored_edge_orientations(surface, edge_ids):
    """Reverse selected edge storage directions and update all signed uses."""
    result = {
        "vertices": list(surface["vertices"]),
        "edges": dict(surface["edges"]),
        "faces": [list(face) for face in surface["faces"]],
        "boundary_cycles": [list(cycle) for cycle in surface["boundary_cycles"]],
    }
    for eid in edge_ids:
        u, v = result["edges"][eid]
        result["edges"][eid] = (v, u)
        result["faces"] = [
            [(edge, -sign if edge == eid else sign) for edge, sign in face]
            for face in result["faces"]
        ]
        result["boundary_cycles"] = [
            [(edge, -sign if edge == eid else sign) for edge, sign in cycle]
            for cycle in result["boundary_cycles"]
        ]
    return result


def test_two_quadrilateral_disks_glue_to_sphere():
    a, b = square("a"), square("b")
    r = M.glue_cellulations(a, b, a["boundary_cycles"][0], b["boundary_cycles"][0])
    assert (r["vertices"], r["edges"], r["faces"]) == (4, 4, 2)
    assert (r["boundary_components"], r["euler_characteristic"], r["genus"]) == (0, 2, 0)


def test_storage_orientation_changes_do_not_change_quotient():
    a, b = square("a"), square("b")
    baseline = M.glue_cellulations(a, b, a["boundary_cycles"][0], b["boundary_cycles"][0])
    b_reversed = reverse_stored_edge_orientations(b, ["be1", "be3"])
    changed = M.glue_cellulations(a, b_reversed, a["boundary_cycles"][0], b_reversed["boundary_cycles"][0])
    assert (changed["vertices"], changed["edges"], changed["faces"],
            changed["euler_characteristic"], changed["genus"]) == (
            baseline["vertices"], baseline["edges"], baseline["faces"],
            baseline["euler_characteristic"], baseline["genus"])
    assert set(changed["orientation_factors"].values()) == {-1, 1}


def test_all_cyclic_offsets_produce_sphere_for_square_disks():
    a, b = square("a"), square("b")
    for offset in range(4):
        r = M.glue_cellulations(a, b, a["boundary_cycles"][0], b["boundary_cycles"][0], offset)
        assert (r["vertices"], r["edges"], r["faces"], r["genus"]) == (4, 4, 2, 0)


def annulus(prefix):
    outer = [f"{prefix}o{i}" for i in range(4)]
    inner = [f"{prefix}i{i}" for i in range(4)]
    edges = {}
    for i in range(4):
        edges[f"{prefix}oE{i}"] = (outer[i], outer[(i + 1) % 4])
        edges[f"{prefix}iE{i}"] = (inner[i], inner[(i + 1) % 4])
        edges[f"{prefix}sE{i}"] = (outer[i], inner[i])
    faces = []
    for i in range(4):
        j = (i + 1) % 4
        faces.append([(f"{prefix}oE{i}", 1), (f"{prefix}sE{j}", 1),
                      (f"{prefix}iE{i}", -1), (f"{prefix}sE{i}", -1)])
    outer_cycle = [(f"{prefix}oE{i}", 1) for i in range(4)]
    inner_cycle = [(f"{prefix}iE{i}", -1) for i in (3, 2, 1, 0)]
    return {"vertices": outer + inner, "edges": edges, "faces": faces,
            "boundary_cycles": [outer_cycle, inner_cycle]}


def test_nonselected_boundaries_survive():
    a = annulus("a")
    b = square("b")
    r = M.glue_cellulations(a, b, a["boundary_cycles"][0], b["boundary_cycles"][0])
    assert r["boundary_components"] == 1
    assert len(r["remaining_boundary_cycles"]) == 1
    assert (r["euler_characteristic"], r["genus"]) == (1, 0)
def triangle(prefix):
    vertices = [f"{prefix}v{i}" for i in range(3)]
    edges = {f"{prefix}e{i}": (vertices[i], vertices[(i + 1) % 3]) for i in range(3)}
    cycle = [(f"{prefix}e{i}", 1) for i in range(3)]
    return {"vertices": vertices, "edges": edges, "faces": [cycle], "boundary_cycles": [cycle]}


def test_unequal_boundary_lengths_rejected():
    a, b = square("a"), triangle("b")
    with pytest.raises(ValueError, match="common subdivision"):
        M.glue_cellulations(a, b, a["boundary_cycles"][0], b["boundary_cycles"][0])


def test_selected_cycle_must_be_declared():
    a, b = square("a"), square("b")
    with pytest.raises(ValueError, match="declared boundary"):
        M.glue_cellulations(a, b, [("missing", 1)] * 4, b["boundary_cycles"][0])


def test_incoherent_face_orientation_rejected():
    a = square("a")
    a["faces"][0][1] = (a["faces"][0][1][0], -1)
    with pytest.raises(ValueError, match="closed oriented walk"):
        M.validate_surface(a)


def test_boundary_must_cover_exactly_one_sided_edges():
    a = square("a")
    a["boundary_cycles"] = []
    with pytest.raises(ValueError, match="one-sided face edges"):
        M.validate_surface(a)


def test_quotient_faces_are_closed_and_oriented():
    a, b = square("a"), square("b")
    r = M.glue_cellulations(a, b, a["boundary_cycles"][0], b["boundary_cycles"][0])
    for face in r["face_boundaries"]:
        M.closed_walk(r["quotient_edges"], face)


def test_edge_orientation_factor_formula():
    a, b = square("a"), square("b")
    # Reverse the stored orientation of one B edge; its signed boundary use flips too.
    b = reverse_stored_edge_orientations(b, ["be0"])
    r = M.glue_cellulations(a, b, a["boundary_cycles"][0], b["boundary_cycles"][0])
    data = {eb: factor for _, eb, _, _, factor in r["paired_edges"]}
    assert data["be0"] == 1
    assert data["be1"] == -1

def test_disconnected_input_patch_rejected():
    a = square("a")
    extra = square("ax")
    a["vertices"] += extra["vertices"]
    a["edges"].update(extra["edges"])
    a["faces"] += extra["faces"]
    a["boundary_cycles"] += extra["boundary_cycles"]
    b = square("b")
    with pytest.raises(ValueError, match="input patch must be connected"):
        M.glue_cellulations(a, b, a["boundary_cycles"][0], b["boundary_cycles"][0])
