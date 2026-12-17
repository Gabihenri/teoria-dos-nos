#!/usr/bin/env python3
"""Verify the locked-clasp / residual-extreme decomposition in Carmi–Cohen §5.1.2.

This is a finite combinatorial audit of state labels only. It does not verify
Reidemeister moves, planar embeddings, or the geometric proof of G2.
"""
from itertools import product

SIGNS = ("+", "-")
ALPHA = "all-negative"
OMEGA = "all-positive"

# [s0 s0'; s1 s1'] in the paper's order (y0,y0',yL+1,yL+1').
LOCKED = {
    "M_+-": ("+", "+", "-", "-"),
    "M_-+": ("-", "-", "+", "+"),
    "M_++": ("+", "+", "+", "+"),
    "M_--": ("-", "-", "-", "-"),
}
EXTREME_PAIRS = {
    "M_+-": (ALPHA, OMEGA),
    "M_-+": (ALPHA, OMEGA),
    "M_++": (ALPHA, OMEGA),
    "M_--": (ALPHA, OMEGA),
}
EXCEPTIONAL = {
    ("M_++", ALPHA),
    ("M_--", OMEGA),
}


def verify():
    all_y = set(product(SIGNS, repeat=4))
    locked_vectors = set(LOCKED.values())
    assert len(all_y) == 16
    assert len(locked_vectors) == 4
    assert all_y - locked_vectors == {
        state for state in all_y
        if (state[0] != state[1]) or (state[2] != state[3])
    }

    special = {
        (machine, z)
        for machine, z_values in EXTREME_PAIRS.items()
        for z in z_values
    }
    assert len(special) == 6 + 2
    assert EXCEPTIONAL <= special
    algebraically_escapable = special - EXCEPTIONAL
    assert len(algebraically_escapable) == 6
    assert len(EXCEPTIONAL) == 2

    # The direct G1 locus has 12 clasp states for every residual Z state.
    direct_y_count = len(all_y - locked_vectors)
    assert direct_y_count == 12

    return {
        "clasp_states": len(all_y),
        "directly_reducible_clasp_states": direct_y_count,
        "locked_clasp_states": len(locked_vectors),
        "special_locked_residual_pairs": len(special),
        "algebraically_escapable_pairs": len(algebraically_escapable),
        "exceptional_G2_pairs": len(EXCEPTIONAL),
        "locked_states": {key: list(value) for key, value in LOCKED.items()},
        "escapable_pairs": sorted(algebraically_escapable),
        "exceptional_pairs": sorted(EXCEPTIONAL),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(verify(), indent=2))
