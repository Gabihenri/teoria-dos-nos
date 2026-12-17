import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_388_polygon_schema_genus_audit.py"
SPEC = importlib.util.spec_from_file_location("ah7388", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_both_ah387_relators_are_genus_three_polygon_schemas():
    result = M.verify()
    assert result["same_surface_schema_type"]
    for key in ("geometric_relator_schema", "graph_of_spaces_relator_schema"):
        schema = result[key]
        assert schema["vertex_classes"] == 1
        assert schema["edge_classes"] == 6
        assert schema["euler_characteristic"] == -4
        assert schema["orientable_genus_from_polygon_schema"] == 3


def test_standard_genus_one_commutator_schema():
    schema = M.polygon_schema_invariants([
        ("a", 1), ("b", 1), ("a", -1), ("b", -1)
    ])
    assert schema["vertex_classes"] == 1
    assert schema["euler_characteristic"] == 0
    assert schema["orientable_genus_from_polygon_schema"] == 1


def test_rejects_generator_with_wrong_occurrence_count():
    with pytest.raises(ValueError, match="exactly twice"):
        M.polygon_schema_invariants([("a", 1), ("a", -1), ("b", 1), ("c", -1)])


def test_rejects_same_orientation_pairing():
    with pytest.raises(ValueError, match="opposite signs"):
        M.polygon_schema_invariants([("a", 1), ("b", 1), ("a", 1), ("b", -1)])


def test_rejects_nonunit_exponent():
    with pytest.raises(ValueError, match="exponent"):
        M.polygon_schema_invariants([("a", 2), ("b", 1), ("a", -1), ("b", -1)])
