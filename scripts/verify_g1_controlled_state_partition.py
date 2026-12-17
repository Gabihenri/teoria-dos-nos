#!/usr/bin/env python3
"""Audit the textual 12-state partition in Proposition 5.12(G1).

This verifies only the combinatorial sign-state partition. It does not certify
any Reidemeister move or geometric realization.
"""
from itertools import product

SIGNS = ("+", "-")
ALL_STATES = set(product(SIGNS, repeat=4))


def classify(state):
    y0, yp0, y1, yp1 = state
    left_mixed = y0 != yp0
    right_mixed = y1 != yp1
    if left_mixed and not right_mixed:
        return "I"
    if not left_mixed and right_mixed:
        return "II"
    if left_mixed and right_mixed:
        return "III"
    return "locked"


def controlled_states():
    return {state for state in ALL_STATES if classify(state) != "locked"}


def verify_partition():
    groups = {
        label: {state for state in ALL_STATES if classify(state) == label}
        for label in ("I", "II", "III")
    }
    locked = {state for state in ALL_STATES if classify(state) == "locked"}
    assert len(ALL_STATES) == 16
    assert len(locked) == 4
    assert all(len(group) == 4 for group in groups.values())
    assert sum(map(len, groups.values())) == 12
    assert set.union(*groups.values()).isdisjoint(locked)
    assert set.union(*groups.values()) == controlled_states()
    assert all(groups[a].isdisjoint(groups[b]) for a in groups for b in groups if a < b)
    return {
        "total_sign_states": len(ALL_STATES),
        "locked_states": len(locked),
        "controlled_states": len(controlled_states()),
        "group_sizes": {key: len(value) for key, value in groups.items()},
        "groups": {
            key: [list(state) for state in sorted(value)]
            for key, value in groups.items()
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(verify_partition(), indent=2))
