import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_399_global_pants_compression.py"
SPEC = importlib.util.spec_from_file_location("ah7399", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_four_local_rank_two_groups_compress_to_eight_generators():
    result = M.verify()
    assert result["vertex_surface_count"] == 4
    assert result["local_rank_two_groups"] == 4
    assert result["local_generators_before_compression"] == 116
    assert result["compressed_local_generators"] == 8


def test_five_gluings_leave_five_edge_relators_and_two_stable_letters():
    result = M.verify()
    assert result["stable_letter_count"] == 2
    assert result["edge_identification_relator_count"] == 5
    assert len(result["compressed_generators"]) == 10
    assert len(result["compressed_edge_relators"]) == 5


def test_compressed_relations_are_respected_and_generators_span_cellular_F5():
    result = M.verify()
    assert result["all_compressed_edge_relators_vanish_in_cellular_F5"]
    assert result["compressed_generators_generate_cellular_F5"]
    assert result["folded_subgroup_certificate"]["is_full_rose"]


def test_compression_preserves_the_established_global_isomorphism():
    result = M.verify()
    assert result["full_118_generator_presentation_has_two_sided_isomorphism"]
    assert result["compressed_presentation_is_tietze_equivalent_to_full_graph_presentation"]
    assert result["global_group"] == "F5"
