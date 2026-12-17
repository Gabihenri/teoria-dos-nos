import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_405_abelianized_nielsen_factorization.py"
SPEC = importlib.util.spec_from_file_location("ah7405", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_unimodular_inverse_is_exact():
    matrix = [[1, 2], [0, 1]]
    inverse = M._inverse_unimodular(matrix)
    assert M._matmul(matrix, inverse) == M._identity(2)
    assert M._matmul(inverse, matrix) == M._identity(2)


def test_elementary_row_factorization_reconstructs_identity():
    matrix = [[1, 2], [0, 1]]
    operations = M._factor_row_operations(matrix)
    assert M._apply_row_operations(matrix, operations) == M._identity(2)


def test_all_eighteen_relative_transitions_factor():
    result = M.verify()
    assert result["transition_count"] == 18
    assert result["all_relative_matrices_unimodular"]
    assert result["all_18_factorizations_verified"]
    assert all(item["factorization_verified"] for item in result["transitions"])


def test_factorization_scope_is_only_abelianized():
    assert "not yet lifts to free-word substitutions" in M.verify()["scope"]
