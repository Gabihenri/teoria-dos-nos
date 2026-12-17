import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_344_generator_incidence_rigidity.py"
SPEC = importlib.util.spec_from_file_location("ah7344_incidence", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_toggle_intersections_partition_into_singletons():
    result = MODULE.verify()
    assert result["toggle_intersections"] == [[1], [2], [3]]
    assert result["toggle_intersections_partition"] is True


def test_lower_fibre_forces_three_private_witnesses():
    result = MODULE.verify()
    assert result["lower_fibre_private_witnesses"] == [[4], [5], [6]]
    assert result["exact_lower_fibre"] == [7, 15]


def test_incidence_matrix_is_permutation_identity():
    result = MODULE.verify()
    assert result["incidence_matrix_rows_toggle_elements_columns_base_generators"] == [
        [True, False, False],
        [False, True, False],
        [False, False, True],
    ]


def test_scope_is_explicitly_limited():
    assert "does not prove" in MODULE.verify()["scope"]
