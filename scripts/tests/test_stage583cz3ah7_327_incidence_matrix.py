import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_327_incidence_matrix.py"
SPEC = importlib.util.spec_from_file_location("ah7327_matrix", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_exact_incidence_matrix_and_columns():
    result = MODULE.verify_incidence_matrix()
    assert result["incidence_matrix"] == [
        [1, 1, 1], [1, 0, 0], [1, 0, 1],
        [1, 0, 0], [0, 1, 1], [0, 0, 1],
    ]
    assert result["all_columns_reconstructed_from_blocker_sets"]


def test_three_distinct_columns_and_five_distinct_rows():
    result = MODULE.verify_incidence_matrix()
    assert len(result["distinct_column_patterns"]) == 3
    assert result["distinct_row_patterns"] == 5


def test_external_slice_does_not_cover_residual_elements():
    assert MODULE.verify_incidence_matrix()["external_slice_avoids_all_residual_elements"]
