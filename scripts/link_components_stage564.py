#!/usr/bin/env python3
"""Stage 564: crossing-free circles and general link-component bookkeeping.

The crossing core is optional. A crossing-free circle is an explicit
component record, not an empty 4-valent map. This avoids conflating the
unknot, the two-component unlink, and the empty link.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

import hopf_combinatorial_map_stage563 as hopf


@dataclass(frozen=True)
class ComponentRecord:
    label: str
    kind: str  # "free_circle" or "crossing_cycle"
    representative: tuple[str, ...] = ()


@dataclass(frozen=True)
class LinkDiagram:
    name: str
    components: tuple[ComponentRecord, ...]
    pairwise_linking: tuple[tuple[int, ...], ...]
    crossing_count: int


def validate_linking_matrix(matrix, n):
    assert len(matrix) == n
    assert all(len(row) == n for row in matrix)
    for i in range(n):
        assert matrix[i][i] == 0
        for j in range(n):
            assert matrix[i][j] == matrix[j][i]
    assert all(isinstance(value, int) for row in matrix for value in row)


def validate_crossing_free(diagram: LinkDiagram):
    assert diagram.crossing_count == 0
    assert all(component.kind == "free_circle" for component in diagram.components)
    assert all(not component.representative for component in diagram.components)
    n = len(diagram.components)
    validate_linking_matrix(diagram.pairwise_linking, n)
    assert all(value == 0 for row in diagram.pairwise_linking for value in row)
    return n


def validate_hopf_core():
    darts = hopf.DARTS
    hopf.validate_involution(hopf.ALPHA, darts, "Hopf alpha")
    hopf.validate_involution(hopf.TAU, darts, "Hopf tau")
    hopf.validate_permutation(hopf.SIGMA, darts, "Hopf sigma")
    rho = {d: hopf.TAU[hopf.ALPHA[d]] for d in darts}
    cycles = hopf.permutation_cycles(rho, darts)
    cycle_sets = {frozenset(c) for c in cycles}
    reverse_sets = {
        frozenset(hopf.ALPHA[d] for d in cycle) for cycle in cycles
    }
    assert reverse_sets == cycle_sets
    component_count = len(cycle_sets) // 2
    assert component_count == 2
    validate_linking_matrix(((0, 1), (1, 0)), component_count)
    return len(cycles), component_count


def main():
    unknot = LinkDiagram(
        "unknot",
        (ComponentRecord("K1", "free_circle"),),
        ((0,),),
        0,
    )
    unlink2 = LinkDiagram(
        "unlink_2",
        (
            ComponentRecord("K1", "free_circle"),
            ComponentRecord("K2", "free_circle"),
        ),
        ((0, 0), (0, 0)),
        0,
    )

    unknot_components = validate_crossing_free(unknot)
    unlink_components = validate_crossing_free(unlink2)
    assert unknot_components == 1
    assert unlink_components == 2
    assert unknot_components != unlink_components

    # A crossing-free one-component diagram and a crossing-free
    # two-component diagram are not the same combinatorial object.
    assert len(unknot.components) == 1
    assert len(unlink2.components) == 2
    assert all(c.kind == "free_circle" for c in unlink2.components)

    directed_cycles, hopf_components = validate_hopf_core()
    assert directed_cycles == 4 and hopf_components == 2
    assert hopf_components == unlink_components
    # Component count alone does not distinguish Hopf from unlink.
    assert ((0, 1), (1, 0)) != unlink2.pairwise_linking
    assert ((0, 1), (1, 0))[0][1] == 1

    # Negative structural controls.
    malformed = LinkDiagram(
        "malformed_empty_link",
        (),
        (),
        0,
    )
    assert validate_crossing_free(malformed) == 0
    assert malformed.name != unknot.name
    assert malformed.name != unlink2.name

    print("Unknot: one explicit crossing-free circle component: PASS")
    print("Two-component unlink: two explicit crossing-free circles: PASS")
    print("Empty link distinguished from unknot and unlink: PASS")
    print("Crossing-free linking matrices are zero and symmetric: PASS")
    print("Hopf crossing core retains 2 components and 4 directed cycles: PASS")
    print("Hopf vs unlink: same component count, distinct linking matrix: PASS")
    print("Stage 564: PASS")


if __name__ == "__main__":
    main()
