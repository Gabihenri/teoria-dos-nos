import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_372_disk_band_decomposition.py"
SPEC = importlib.util.spec_from_file_location("ah7372", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_reference_examples_have_expected_surface_types():
    result = M.verify()["examples"]
    assert result["disk"] == {
        "darts": 2, "vertices": 2, "bands": 1,
        "boundary_components": 1, "euler_characteristic": 1, "genus": 0,
    }
    assert result["annulus"] == {
        "darts": 2, "vertices": 1, "bands": 1,
        "boundary_components": 2, "euler_characteristic": 0, "genus": 0,
    }
    assert result["torus_one_vertex_two_bands"] == {
        "darts": 4, "vertices": 1, "bands": 2,
        "boundary_components": 1, "euler_characteristic": -1, "genus": 1,
    }


def test_every_dart_is_exactly_one_disk_attachment_and_one_band_end():
    r = M.build_block_decomposition(
        [("a", "b", "A", "B")], [("a", "A"), ("b", "B")]
    )
    attached = [x["dart"] for d in r["vertex_disks"] for x in d["attachments"]]
    ends = [x["dart"] for band in r["bands"] for x in band["attachments"]]
    assert sorted(attached) == sorted(ends) == ["A", "B", "a", "b"]


def test_sigma_rotation_order_is_preserved_on_vertex_disks():
    cycle = ("a", "b", "A", "B")
    r = M.build_block_decomposition([cycle], [("a", "A"), ("b", "B")])
    assert r["vertex_disks"][0]["rotation"] == list(cycle)


def test_band_records_two_short_attachments_and_two_free_sides():
    r = M.build_block_decomposition([("a",), ("b",)], [("a", "b")])
    band = r["bands"][0]
    assert len(band["attachments"]) == 2
    assert len(band["free_sides"]) == 2
    assert band["twist"] == "untwisted"


def test_block_euler_accounting_matches_ribbon_euler_characteristic():
    for vertices, edges in [
        ([("a",), ("b",)], [("a", "b")]),
        ([("a", "b")], [("a", "b")]),
        ([("a", "b", "A", "B")], [("a", "A"), ("b", "B")]),
    ]:
        r = M.build_block_decomposition(vertices, edges)
        assert r["cellular_accounting"]["euler_characteristic"] == (
            r["counts"]["vertices"] - r["counts"]["bands"]
        )


def test_disconnected_ribbon_graph_is_rejected():
    with pytest.raises(ValueError, match="connected"):
        M.build_block_decomposition(
            [("a",), ("b",), ("c",), ("d",)],
            [("a", "b"), ("c", "d")],
        )


def test_dart_missing_from_vertex_rotations_is_rejected():
    with pytest.raises(ValueError, match="cover every dart"):
        M.build_block_decomposition([("a",)], [("a", "b")])


def test_invalid_alpha_pair_is_rejected():
    with pytest.raises(ValueError, match="distinct darts"):
        M.build_block_decomposition([("a",)], [("a", "a")])
