import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_374_boundary_cw_gluing.py"
SPEC = importlib.util.spec_from_file_location("ah7374", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def polygon(prefix, n=4):
    vertices = [f"{prefix}v{i}" for i in range(n)]
    edges = [f"{prefix}e{i}" for i in range(n)]
    return {
        "vertices": vertices,
        "edges": {edges[i]: (vertices[i], vertices[(i + 1) % n]) for i in range(n)},
        "faces": [[(e, 1) for e in edges]],
        "boundary_components": [{"vertices": vertices, "edges": edges}],
    }


def square_annulus(prefix):
    ov = [f"{prefix}o{i}" for i in range(4)]
    iv = [f"{prefix}i{i}" for i in range(4)]
    outer = [f"{prefix}oe{i}" for i in range(4)]
    inner = [f"{prefix}ie{i}" for i in range(4)]
    radial = [f"{prefix}r{i}" for i in range(4)]
    edges = {}
    for i in range(4):
        edges[outer[i]] = (ov[i], ov[(i + 1) % 4])
        edges[inner[i]] = (iv[i], iv[(i + 1) % 4])
        edges[radial[i]] = (ov[i], iv[i])
    faces = []
    for i in range(4):
        j = (i + 1) % 4
        faces.append([(outer[i], 1), (radial[j], 1),
                      (inner[i], -1), (radial[i], -1)])
    return {
        "vertices": ov + iv, "edges": edges, "faces": faces,
        "boundary_components": [
            {"vertices": ov, "edges": outer},
            {"vertices": iv, "edges": inner},
        ],
    }


def test_two_disks_glued_along_boundary_form_sphere_euler_two():
    result = M.glue_along_boundary_circles(polygon("a"), polygon("b"), [(0, 0)])
    assert result["quotient_counts"] == {
        "vertices": 4, "edges": 4, "faces": 2, "euler_characteristic": 2
    }


def test_annulus_plus_disk_has_disk_euler_characteristic_and_one_boundary_left():
    result = M.glue_along_boundary_circles(
        square_annulus("a"), polygon("d"), [(0, 0)], [2]
    )
    assert result["quotient_counts"] == {
        "vertices": 8, "edges": 12, "faces": 5, "euler_characteristic": 1
    }
    assert result["unpaired_left_boundaries"] == [1]
    assert result["unpaired_right_boundaries"] == []


@pytest.mark.parametrize("offset", range(4))
def test_all_cyclic_offsets_preserve_sphere_euler_characteristic(offset):
    result = M.glue_along_boundary_circles(
        polygon("a"), polygon("b"), [(0, 0)], [offset]
    )
    assert result["quotient_counts"]["euler_characteristic"] == 2


def test_two_boundary_components_can_be_glued_independently():
    result = M.glue_along_boundary_circles(
        square_annulus("a"), square_annulus("b"),
        [(0, 0), (1, 1)], [0, 2]
    )
    assert result["quotient_counts"] == {
        "vertices": 8, "edges": 16, "faces": 8, "euler_characteristic": 0
    }
    assert result["unpaired_left_boundaries"] == []
    assert result["unpaired_right_boundaries"] == []


def test_unequal_boundary_subdivisions_are_rejected():
    with pytest.raises(ValueError, match="equal subdivisions"):
        M.glue_along_boundary_circles(polygon("a", 4), polygon("b", 3), [(0, 0)])


def test_invalid_offset_is_rejected():
    with pytest.raises(ValueError, match="offset"):
        M.glue_along_boundary_circles(polygon("a"), polygon("b"), [(0, 0)], [4])


def test_boundary_edge_with_wrong_endpoint_order_is_rejected():
    a = polygon("a")
    a["boundary_components"][0]["edges"][0] = "a_missing"
    with pytest.raises(ValueError, match="unknown cells"):
        M.glue_along_boundary_circles(a, polygon("b"), [(0, 0)])


def test_boundary_component_cannot_be_paired_twice():
    a = {"vertices": ["a0", "a1", "a2", "a3"],
         "edges": {"ae0": ("a0", "a1"), "ae1": ("a1", "a2"),
                   "ae2": ("a2", "a3"), "ae3": ("a3", "a0")},
         "faces": [[("ae0", 1)]],
         "boundary_components": [{"vertices": ["a0", "a1", "a2", "a3"],
                                  "edges": ["ae0", "ae1", "ae2", "ae3"]}]}
    with pytest.raises(ValueError, match="more than once"):
        M.glue_along_boundary_circles(a, polygon("b"), [(0, 0), (0, 0)])


def test_face_attaching_words_are_rewritten_to_quotient_edge_ids():
    result = M.glue_along_boundary_circles(polygon("a"), polygon("b"), [(0, 0)])
    assert len(result["quotient_faces"]) == 2
    assert all(len(face["boundary_word"]) == 4 for face in result["quotient_faces"])
    assert all(eid in {x[0] for x in result["quotient_faces"][0]["boundary_word"] +
                       result["quotient_faces"][1]["boundary_word"]}
               for face in result["quotient_faces"] for eid, _ in face["boundary_word"])
