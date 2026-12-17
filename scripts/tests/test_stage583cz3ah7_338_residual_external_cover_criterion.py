import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_338_residual_external_cover_criterion.py"
SPEC = importlib.util.spec_from_file_location("ah7338_residual_criterion", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


@pytest.fixture(scope="module")
def result():
    return MODULE.verify()


def test_ah322_residual_external_cover_is_unique(result):
    data = result["witnesses"]["AH.7.322"]
    assert data["residual"] == 80
    assert data["admissible_external_indices"] == (3, 5)
    assert data["residual_cover_subsets"] == (40,)
    assert data["full_fibre_size"] == 10
    assert data["fibre_external_parts_equal_slice"]


def test_ah335_residual_external_cover_is_unique(result):
    data = result["witnesses"]["AH.7.335"]
    assert data["residual"] == 448
    assert data["admissible_external_indices"] == (4, 5)
    assert data["residual_cover_subsets"] == (48,)
    assert data["full_fibre_size"] == 9
    assert data["fibre_external_parts_equal_slice"]


def test_all_26_ah336_survivors_satisfy_the_criterion(result):
    assert result["AH337_local_mutation_class"] == {
        "families_examined": 36051,
        "survivors": 26,
        "families_satisfying_unique_residual_external_cover": 26,
        "all_26_saturate_the_same_external_slice": True,
    }


def test_criterion_is_exact_not_merely_sufficient():
    # With fixed I,Z, every admissible external subset covering Z\union(I)
    # gives a representation I union J' of Z, and conversely.
    generators = (0b0011, 0b1100, 0b0101)
    internal = 0b001
    upper = 0b1111
    data = MODULE.residual_external_cover_data(
        generators, internal, 0b110, upper
    )
    assert data["residual_cover_subsets"] == (0b010, 0b110)
    assert not data["criterion_holds"]
    assert not data["fibre_external_parts_equal_slice"]
