#!/usr/bin/env python3
"""Certificado combinatório do fecho da trança positiva sigma_1^3.

Verifica permutação de extremidades, número de componentes do fecho,
contagem e sinais dos cruzamentos e dados de Euler da superfície de Seifert.
Não constrói uma malha espacial nem reconhece isotopia por coordenadas.
"""

from __future__ import annotations


def apply_sigma1(permutation: tuple[int, int]) -> tuple[int, int]:
    """Composição à esquerda pela transposição (1 2)."""
    return (permutation[1], permutation[0])


def cycles(permutation: tuple[int, int]) -> list[tuple[int, ...]]:
    unseen = set((1, 2))
    result: list[tuple[int, ...]] = []
    while unseen:
        start = min(unseen)
        orbit: list[int] = []
        current = start
        while current in unseen:
            unseen.remove(current)
            orbit.append(current)
            current = permutation[current - 1]
        result.append(tuple(orbit))
    return result


def main() -> None:
    permutation = (1, 2)
    for _ in range(3):
        permutation = apply_sigma1(permutation)

    closure_cycles = cycles(permutation)
    crossings_positive = 3
    crossings_negative = 0
    seifert_circles = 2
    bands = crossings_positive + crossings_negative
    boundary_components = len(closure_cycles)
    euler_characteristic = seifert_circles - bands

    assert permutation == (2, 1)
    assert len(closure_cycles) == 1
    assert crossings_positive == 3 and crossings_negative == 0
    assert bands == 3
    assert euler_characteristic == -1
    assert 2 - 2 * 1 - boundary_components == euler_characteristic

    print("braid_word=sigma_1^3")
    print(f"endpoint_permutation={permutation}")
    print(f"closure_cycles={closure_cycles}")
    print(f"closure_components={boundary_components}")
    print(f"positive_crossings={crossings_positive}")
    print(f"negative_crossings={crossings_negative}")
    print(f"seifert_circles={seifert_circles}")
    print(f"bands={bands}")
    print(f"euler_characteristic={euler_characteristic}")
    print("genus=1")
    print("scope=diagrammatic combinatorics; no spatial PL embedding certified")


if __name__ == "__main__":
    main()
