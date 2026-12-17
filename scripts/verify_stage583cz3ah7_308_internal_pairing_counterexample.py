#!/usr/bin/env python3
"""AH.7.308: exact counterexample to naive internal-cover pairing."""
from itertools import combinations


# Eight generators on an eight-element universe; bit k represents element k+1.
GENERATORS = (35, 26, 4, 11, 118, 129, 129, 129)
Y = 63
Z = 127
S = 7
REDUNDANT_INDEX = 3
EXTERNAL_J = 16
UNIVERSE = 255


def union_of(generators, subset):
    result = 0
    for i, generator in enumerate(generators):
        if subset & (1 << i):
            result |= generator
    return result


def fibre(generators, target):
    return [s for s in range(1 << len(generators))
            if union_of(generators, s) == target]


def connected(generators):
    seen, stack = 1, [0]
    while stack:
        i = stack.pop()
        for j in range(len(generators)):
            if not (seen >> j) & 1 and generators[i] & generators[j]:
                seen |= 1 << j
                stack.append(j)
    return seen == (1 << len(generators)) - 1


def external_slices(generators, y, z, internal_mask):
    external_mask = ((1 << len(generators)) - 1) ^ internal_mask
    outside_target = z & ~y
    slices = []
    for j in range(1 << len(generators)):
        if j & ~external_mask:
            continue
        outside_union = union_of(generators, j) & ~y
        if outside_union == outside_target:
            slices.append(j)
    return slices


def internal_cover_profile(generators, y, z, internal_mask, toggle, j):
    q_masks = []
    for k in range(1 << len(generators)):
        if k & ~internal_mask:
            continue
        if union_of(generators, k | j) == z:
            q_masks.append(k)
    a = sum(not (k & (1 << toggle)) for k in q_masks)
    paired_with_toggle = sum(
        bool(k & (1 << toggle)) and
        ((k ^ (1 << toggle)) in q_masks)
        for k in q_masks
    )
    u = sum(
        bool(k & (1 << toggle)) and
        ((k ^ (1 << toggle)) not in q_masks)
        for k in q_masks
    )
    return {
        "q": len(q_masks),
        "a_without_toggle": a,
        "paired_with_toggle": paired_with_toggle,
        "u_unpaired_with_toggle": u,
        "identity_q_equals_2a_plus_u": len(q_masks) == 2 * a + u,
        "internal_cover_masks": q_masks,
    }


def verify():
    g = GENERATORS
    assert len(g) == 8 and all(x > 0 for x in g)
    assert union_of(g, (1 << 8) - 1) == UNIVERSE
    assert connected(g)
    assert (g[0] & g[3]).bit_count() >= 2

    y_fibre = fibre(g, Y)
    assert y_fibre == [S, S | (1 << REDUNDANT_INDEX)]
    assert (g[REDUNDANT_INDEX] & ~Y) == 0

    internal_mask = S | (1 << REDUNDANT_INDEX)
    slices = external_slices(g, Y, Z, internal_mask)
    assert slices == [EXTERNAL_J]

    profile = internal_cover_profile(
        g, Y, Z, internal_mask, REDUNDANT_INDEX, EXTERNAL_J
    )
    assert profile["q"] == 10
    assert profile["a_without_toggle"] == 2
    assert profile["paired_with_toggle"] == 2
    assert profile["u_unpaired_with_toggle"] == 6
    assert profile["identity_q_equals_2a_plus_u"]
    assert profile["u_unpaired_with_toggle"] > profile["a_without_toggle"]

    z_fibre = fibre(g, Z)
    assert len(z_fibre) == 10
    assert sorted(k | EXTERNAL_J for k in profile["internal_cover_masks"]) == z_fibre

    return {
        "generators_masks": list(g),
        "universe_mask": UNIVERSE,
        "Y_mask": Y,
        "Z_mask": Z,
        "double_fibre_Y_representations": y_fibre,
        "unique_external_slice": slices,
        **profile,
        "Z_fibre_size": len(z_fibre),
        "connected": True,
        "covering": True,
        "has_C4": True,
    }


if __name__ == "__main__":
    print(verify())
