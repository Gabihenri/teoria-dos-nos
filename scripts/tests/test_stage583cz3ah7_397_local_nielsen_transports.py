import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_397_local_nielsen_transports.py"
SPEC = importlib.util.spec_from_file_location("ah7397", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_all_four_vertex_surfaces_have_explicit_inverse_nielsen_maps():
    result = M.verify()
    assert result["vertex_surface_count"] == 4
    assert result["local_free_graph_ranks"] == [29, 29, 29, 29]
    assert result["total_forward_generator_maps"] == 116
    assert result["total_inverse_generator_maps"] == 116
    assert result["all_local_compositions_are_identity"]


def test_all_face_attaching_loops_are_transported_exactly():
    result = M.verify()
    assert result["all_face_boundary_loops_transport_exactly"]
    assert result["total_face_loops_checked"] == sum(
        surface["faces"] for surface in result["surfaces"]
    )


def test_all_local_boundary_inclusions_are_transported_exactly():
    result = M.verify()
    assert result["all_boundary_inclusions_transport_exactly"]
    assert result["total_boundary_components_checked"] == 12


def test_nielsen_maps_are_nontrivial_and_mutually_explicit():
    result = M.verify()
    for surface in result["surfaces"]:
        assert surface["both_compositions_are_identity"]
        assert len(surface["forward_map"]) == 29
        assert len(surface["inverse_map"]) == 29
