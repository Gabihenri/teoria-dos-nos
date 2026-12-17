import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_381_fundamental_group_presentations.py"
SPEC = importlib.util.spec_from_file_location("ah7381", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_disk_and_sphere_have_trivial_first_homology_rank():
    result = M.verify()["examples"]
    assert result["disk"]["b1_over_Q"] == 0
    assert result["sphere_from_gluing"]["b1_over_Q"] == 0


def test_annulus_has_one_independent_first_homology_class():
    result = M.verify()["examples"]["annulus"]
    assert result["b1_over_Q"] == 1


def test_torus_presentation_has_two_generators_and_commutator_relator():
    result = M.verify()
    torus = result["examples"]["torus"]
    assert torus["generator_count"] == 2
    assert torus["relator_count"] == 1
    assert torus["b1_over_Q"] == 2
    assert result["torus_relation"] == [
        ("g1", 1), ("g2", 1), ("g1", -1), ("g2", -1)
    ]


def test_capping_annulus_by_disk_kills_first_homology_rank():
    result = M.verify()["examples"]["annulus_capped_by_disk"]
    assert result["b1_over_Q"] == 0


def test_each_face_contributes_a_cellular_relator():
    result = M.verify()["examples"]
    for example in result.values():
        assert example["relator_count"] >= 1
