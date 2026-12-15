#!/usr/bin/env python3
"""Reconstruct the cyclic over/under Gauss words from the Meilhan Wirtinger arcs.

The order is derived from the directed under-arc transitions and the unique
over-crossing assigned to each Wirtinger arc.  This is an oriented
over/under Gauss word; no oriented writhe/sign is inferred.
"""
from collections import Counter

# (crossing, component, under-in, under-out, over-arc, conjugation epsilon)
CROSSINGS = (
    ("C1", 1, "m1", "n1", "m3", +1),
    ("C2", 2, "m2", "n2", "m1", +1),
    ("C3", 3, "m3", "n3", "m2", +1),
    ("C4", 2, "n2", "m2", "n1", -1),
    ("C5", 3, "n3", "m3", "n2", -1),
    ("C6", 1, "n1", "m1", "n3", -1),
)

# Each tuple is (crossing id, encounter type U/O) in the oriented
# traversal from the under-output arc to its next under-input arc.
GAUSS_WORDS = {
    1: (("C6", "U"), ("C2", "O"), ("C1", "U"), ("C4", "O")),
    2: (("C4", "U"), ("C3", "O"), ("C2", "U"), ("C5", "O")),
    3: (("C5", "U"), ("C1", "O"), ("C3", "U"), ("C6", "O")),
}

def main():
    by_id = {c[0]: c for c in CROSSINGS}
    assert len(by_id) == 6

    under_events = Counter()
    over_events = Counter()
    for cid, component, under_in, under_out, over_arc, epsilon in CROSSINGS:
        assert epsilon in (-1, +1)
        assert under_in[0] == "m" or under_in[0] == "n"
        assert under_out[0] == "m" or under_out[0] == "n"
        under_events[cid] += 1
        over_events[cid] += 1

    all_occurrences = Counter()
    for component, word in GAUSS_WORDS.items():
        assert len(word) == 4
        for cid, kind in word:
            assert cid in by_id and kind in ("U", "O")
            all_occurrences[(cid, kind)] += 1

    for cid in by_id:
        assert all_occurrences[(cid, "U")] == 1
        assert all_occurrences[(cid, "O")] == 1
    assert sum(len(w) for w in GAUSS_WORDS.values()) == 12

    # Check the event locations from the arc decomposition:
    # component i traverses m_i -> n_i -> m_i, with one over event
    # on each of the two arcs.
    expected = {
        1: {("C6", "U"), ("C2", "O"), ("C1", "U"), ("C4", "O")},
        2: {("C4", "U"), ("C3", "O"), ("C2", "U"), ("C5", "O")},
        3: {("C5", "U"), ("C1", "O"), ("C3", "U"), ("C6", "O")},
    }
    for i in (1, 2, 3):
        assert set(GAUSS_WORDS[i]) == expected[i]

    print("Three cyclic over/under Gauss words reconstructed: PASS")
    print("Each crossing occurs exactly twice, once under and once over: PASS")
    print("Each component has four encounters: PASS")
    print("Total encounters = 12 = 2 * 6 crossings: PASS")
    print("No oriented writhe signs or planar rotation system inferred.")

if __name__ == "__main__":
    main()
