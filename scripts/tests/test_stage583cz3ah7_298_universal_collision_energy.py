from itertools import product

from scripts.verify_stage583cz3ah7_298_universal_collision_energy import (
    fibre_sizes,
    statistics,
)


def test_non_singleton_fibres_never_have_size_two():
    for m in range(5):
        for generators in product(range(8), repeat=m):
            assert all(n != 2 for n in fibre_sizes(generators))


def test_exact_energy_deficit_identity_for_all_small_maps():
    for m in range(4):
        for generators in product(range(1 << m), repeat=m):
            result = statistics(generators)
            assert result["excess"] == result["identity_rhs"]
            assert result["excess"] >= 0


def test_two_identical_generators_give_equality():
    result = statistics((1, 1))
    assert result["fibre_sizes"] == (1, 3)
    assert result["mu"] == 2
    assert result["deficit"] == 2
    assert result["energy"] == 3
    assert result["excess"] == 0


def test_three_identical_generators_give_strict_inequality():
    result = statistics((1, 1, 1))
    assert result["fibre_sizes"] == (1, 7)
    assert result["deficit"] == 7
    assert result["energy"] == 21
    assert result["excess"] == 21
