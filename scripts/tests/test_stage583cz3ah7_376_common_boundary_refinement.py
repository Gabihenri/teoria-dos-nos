import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_376_common_boundary_refinement.py"
SPEC = importlib.util.spec_from_file_location("ah7376", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def polygon(prefix, n):
    vertices = [f"{prefix}v{i}" for i in range(n)]
    edges = [f"{prefix}e{i}" for i in range(n)]
    return {
        "vertices": vertices,
        "edges": {edges[i]: (vertices[i], vertices[(i + 1) % n]) for i in range(n)},
        "faces": [[(edge, 1) for edge in edges]],
        "boundary_components": [{"vertices": vertices, "edges": edges}],
    }


def test_triangle_square_refine_to_lcm_twelve_and_glue():
    result = M.compose_cw_with_common_refinement(
        polygon("t", 3), polygon("s", 4), [(0, 0)]
    )
    assert result["refinement"][0]["common_subdivision"] == 12
    assert result["quotient"]["quotient_counts"] == {
        "vertices": 12, "edges": 12, "faces": 2, "euler_characteristic": 2
    }


def test_refinement_preserves_each_complex_euler_characteristic():
    original = polygon("p", 5)
    refined = M.subdivide_boundary_component(original, 0, 15)
    assert len(refined["vertices"]) == 15
    assert len(refined["edges"]) == 15
    assert len(refined["faces"]) == 1
    assert len(refined["boundary_components"][0]["edges"]) == 15
    assert (len(refined["vertices"]) - len(refined["edges"]) + len(refined["faces"])) == 1


def test_negative_face_incidence_is_rewritten_in_reverse_path_order():
    original = polygon("n", 3)
    original["faces"] = [[(edge, -1) for edge in original["boundary_components"][0]["edges"]]]
    refined = M.subdivide_boundary_component(original, 0, 6)
    word = refined["faces"][0]
    assert len(word) == 6
    assert all(sign == -1 for _, sign in word)
    assert word[0][0] == refined["boundary_components"][0]["edges"][1]


def test_two_different_boundary_sizes_are_supported():
    result = M.compose_cw_with_common_refinement(
        polygon("a", 5), polygon("b", 7), [(0, 0)]
    )
    assert result["refinement"][0]["common_subdivision"] == 35
    assert result["quotient"]["quotient_counts"]["euler_characteristic"] == 2


def test_invalid_target_not_multiple_is_rejected():
    with pytest.raises(ValueError, match="positive multiple"):
        M.subdivide_boundary_component(polygon("x", 4), 0, 6)


def test_invalid_boundary_component_index_is_rejected():
    with pytest.raises(ValueError, match="index out of range"):
        M.subdivide_boundary_component(polygon("x", 4), 2, 8)


def test_repeated_pair_is_rejected():
    with pytest.raises(ValueError, match="cannot be paired more than once"):
        M.refine_paired_boundaries(
            polygon("a", 3), polygon("b", 4), [(0, 0), (0, 0)]
        )


def test_unmodified_interior_face_edges_remain_unchanged():
    complex_data = polygon("i", 3)
    complex_data["vertices"].append("center")
    complex_data["edges"]["spoke0"] = ("i_v0", "center")
    complex_data["faces"] = [[("i_e0", 1), ("spoke0", 1)]]
    refined = M.subdivide_boundary_component(complex_data, 0, 6)
    assert ("spoke0", 1) in refined["faces"][0]
    assert "spoke0" in refined["edges"]


def test_refinement_does_not_mutate_input():
    original = polygon("z", 3)
    before = repr(original)
    M.subdivide_boundary_component(original, 0, 9)
    assert repr(original) == before
