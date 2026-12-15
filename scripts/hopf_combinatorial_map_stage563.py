#!/usr/bin/env python3
"""Stage 563: combinatorial map model for an oriented Hopf-link diagram.

Data are deliberately separated; this fixture is the closure of the positive 2-braid sigma_1^2.
The crossing sign itself is inherited from the oriented braid convention, not
computed from the rotation system alone.

Data are deliberately separated:
  alpha: fixed-point-free involution pairing edge darts;
  sigma: vertex rotation permutation (one 4-cycle per crossing);
  tau: fixed-point-free involution pairing opposite darts along strands;
  over_pairs: one of the two tau-pairs at each crossing is designated over.

Faces are cycles of phi = sigma o alpha.  Components are cycles of tau o alpha;
the two orientations of one unoriented component are paired by alpha.
This finite certificate checks the encoded diagram, not arbitrary images.
"""
from __future__ import annotations

from collections import Counter

DARTS = ("a", "b", "c", "d", "A", "B", "C", "D")
VERTICES = ("X", "Y")
VERTEX_DARTS = {
    "X": ("a", "b", "c", "d"),
    "Y": ("A", "D", "C", "B"),
}
ALPHA = {
    "a": "A", "A": "a",
    "b": "B", "B": "b",
    "c": "C", "C": "c",
    "d": "D", "D": "d",
}
SIGMA = {
    "a": "b", "b": "c", "c": "d", "d": "a",
    "A": "D", "D": "C", "C": "B", "B": "A",
}
TAU = {
    "a": "c", "c": "a", "b": "d", "d": "b",
    "A": "C", "C": "A", "B": "D", "D": "B",
}
OVER_PAIRS = {
    "X": frozenset(("a", "c")),
    "Y": frozenset(("B", "D")),
}
ORIENTED_COMPONENT_REPRESENTATIVES = (
    ("a", "C"),
    ("b", "D"),
)


def permutation_cycles(permutation, universe):
    unseen = set(universe)
    result = []
    while unseen:
        start = min(unseen)
        orbit = []
        current = start
        while current in unseen:
            unseen.remove(current)
            orbit.append(current)
            current = permutation[current]
        if current != start:
            raise AssertionError("permutation orbit did not close")
        result.append(tuple(orbit))
    return result


def validate_permutation(permutation, universe, label):
    assert set(permutation) == set(universe), f"{label}: domain mismatch"
    assert set(permutation.values()) == set(universe), f"{label}: not bijective"


def validate_involution(permutation, universe, label):
    validate_permutation(permutation, universe, label)
    assert all(permutation[permutation[x]] == x for x in universe), label
    assert all(permutation[x] != x for x in universe), f"{label}: fixed point"


def canonical_cycle(cycle):
    rotations = [tuple(cycle[i:] + cycle[:i]) for i in range(len(cycle))]
    return min(rotations)


def main():
    validate_involution(ALPHA, DARTS, "alpha edge pairing")
    validate_involution(TAU, DARTS, "tau strand pairing")
    validate_permutation(SIGMA, DARTS, "sigma rotation")

    # Each vertex has exactly one cyclic order and four incident darts.
    assert set(VERTEX_DARTS) == set(VERTICES)
    assert sorted(d for ds in VERTEX_DARTS.values() for d in ds) == sorted(DARTS)
    for vertex, ds in VERTEX_DARTS.items():
        assert set(permutation_cycles(SIGMA, ds)) == {tuple(ds)}
        assert all(TAU[d] in ds for d in ds)
        # The two strand pairs are opposite in the local 4-cycle.
        order = list(ds)
        opposite = {frozenset((order[0], order[2])),
                    frozenset((order[1], order[3]))}
        tau_pairs = {frozenset((d, TAU[d])) for d in ds}
        assert tau_pairs == opposite
        over = OVER_PAIRS[vertex]
        assert over in tau_pairs
        assert len(over) == 2

    # Every graph edge joins one dart at X to one dart at Y.
    edge_pairs = {tuple(sorted((d, ALPHA[d]))) for d in DARTS if d < ALPHA[d]}
    assert len(edge_pairs) == 4
    assert all((d in VERTEX_DARTS["X"]) != (ALPHA[d] in VERTEX_DARTS["X"])
               for d in DARTS)

    # Face permutation phi = sigma o alpha, with the convention fixed here.
    phi = {d: SIGMA[ALPHA[d]] for d in DARTS}
    faces = permutation_cycles(phi, DARTS)
    V, E, F = len(VERTICES), len(edge_pairs), len(faces)
    chi = V - E + F
    assert (V, E, F, chi) == (2, 4, 4, 2)
    genus = (2 - chi) // 2
    assert 2 - chi >= 0 and (2 - chi) % 2 == 0 and genus == 0

    # Strand continuation at each crossing; tau o alpha gives oriented
    # traversal cycles. Alpha pairs the two opposite directions of a component.
    strand_perm = {d: TAU[ALPHA[d]] for d in DARTS}
    strand_cycles = permutation_cycles(strand_perm, DARTS)
    assert len(strand_cycles) == 4
    cycle_sets = {frozenset(cycle) for cycle in strand_cycles}
    paired_sets = {frozenset(ALPHA[d] for d in cycle) for cycle in strand_cycles}
    assert paired_sets == cycle_sets
    assert len(cycle_sets) // 2 == 2

    reps = [tuple(cycle) for cycle in ORIENTED_COMPONENT_REPRESENTATIVES]
    assert len(reps) == 2
    for rep in reps:
        assert canonical_cycle(list(rep)) in {
            canonical_cycle(list(c)) for c in strand_cycles
        }
        reverse_direction = frozenset(ALPHA[d] for d in rep)
        assert reverse_direction in cycle_sets
    assert set(d for rep in reps for d in rep) == {"a", "C", "b", "D"}

    # The two components exchange over/under status between X and Y.
    assert OVER_PAIRS["X"] == frozenset(("a", "c"))
    assert OVER_PAIRS["Y"] == frozenset(("B", "D"))
    assert {ALPHA[d] for d in OVER_PAIRS["X"]} == {"A", "C"}
    assert OVER_PAIRS["Y"] == frozenset(TAU[d] for d in OVER_PAIRS["Y"])

    print("8 darts paired by alpha into 4 graph edges: PASS")
    print("Two 4-valent crossing vertices and cyclic rotations: PASS")
    print("tau pairs opposite half-edges into two strands per crossing: PASS")
    print("Over/under data selects exactly one strand at each crossing: PASS")
    print("Face permutation sigma o alpha has 4 cycles: PASS")
    print("Euler characteristic V-E+F = 2-4+4 = 2; genus 0: PASS")
    print("tau o alpha has 4 directed cycles paired into 2 components: PASS")
    print("Two oriented component representatives verified: PASS")
    print("Stage 563: PASS")
    print("Face boundaries:", faces)
    print("Directed strand cycles:", strand_cycles)


if __name__ == "__main__":
    main()
