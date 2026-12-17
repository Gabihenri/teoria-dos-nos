import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_373_polygonal_cw_presentation.py"
SPEC = importlib.util.spec_from_file_location("ah7373", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_reference_surfaces_have_exact_polygonal_cell_counts():
    out = M.verify()["examples"]
    assert out["disk"]["cell_counts"] == {"V0": 4, "E1": 6, "F2": 3, "chi": 1}
    assert out["annulus"]["cell_counts"] == {"V0": 4, "E1": 6, "F2": 2, "chi": 0}
    assert out["torus"]["cell_counts"] == {"V0": 8, "E1": 12, "F2": 3, "chi": -1}


def test_disk_boundary_is_one_four_edge_cycle():
    r = M.build_polygonal_cw([("a",), ("b",)], [("a", "b")])
    assert r["boundary"]["component_count"] == 1
    assert r["boundary"]["component_edge_lengths"] == [4]


def test_annulus_boundary_is_two_two_edge_cycles():
    r = M.build_polygonal_cw([("a", "b")], [("a", "b")])
    assert r["boundary"]["component_count"] == 2
    assert r["boundary"]["component_edge_lengths"] == [2, 2]


def test_boundary_components_match_refined_phi_cycle_lengths():
    r = M.build_polygonal_cw(
        [("a", "b", "A", "B")], [("a", "A"), ("b", "B")]
    )
    assert r["boundary"]["component_edge_lengths"] == sorted(
        2 * len(c) for c in r["ribbon"]["phi_cycles"]
    )


def test_every_attachment_edge_occurs_in_a_disk_and_band_face():
    r = M.build_polygonal_cw([("a", "b")], [("a", "b")])
    disk_words = [edge for face in r["vertex_disk_faces"] for edge, _ in face["boundary_word"]]
    band_words = [edge for face in r["band_faces"] for edge, _ in face["boundary_word"]]
    for dart in ("a", "b"):
        attachment = ("A", dart)
        assert disk_words.count(attachment) == 1
        assert band_words.count(attachment) == 1


def test_band_face_uses_reversing_short_side_gluings():
    r = M.build_polygonal_cw([("a", "b")], [("a", "b")])
    assert all(x["endpoint_map"] == "reversing"
               for x in r["band_faces"][0]["short_side_gluings"])


def test_euler_characteristic_matches_ribbon_formula():
    examples = [
        ([("a",), ("b",)], [("a", "b")]),
        ([("a", "b")], [("a", "b")]),
        ([("a", "b", "A", "B")], [("a", "A"), ("b", "B")]),
    ]
    for vertices, edges in examples:
        r = M.build_polygonal_cw(vertices, edges)
        c = r["cells"]["counts"]
        assert c["V0"] - c["E1"] + c["F2"] == (
            r["ribbon"]["euler_characteristic"]
        )


def test_disconnected_graph_is_rejected():
    with pytest.raises(ValueError, match="connected"):
        M.build_polygonal_cw(
            [("a",), ("b",), ("c",), ("d",)],
            [("a", "b"), ("c", "d")],
        )


def test_darts_must_be_partitioned_by_vertex_rotations():
    with pytest.raises(ValueError, match="cover every dart"):
        M.build_polygonal_cw([("a",)], [("a", "b")])


def test_invalid_edge_pair_is_rejected():
    with pytest.raises(ValueError, match="distinct darts"):
        M.build_polygonal_cw([("a",)], [("a", "a")])
