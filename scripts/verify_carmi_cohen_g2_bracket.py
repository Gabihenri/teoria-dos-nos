#!/usr/bin/env python3
"""Exact Kauffman-bracket state sum for the 7-crossing PD audit.

Input convention: each crossing is a cyclic 4-tuple (a,b,c,d), with each
edge label appearing exactly twice. The two smoothings are (a,b)(c,d)
and (b,c)(d,a). The first is weighted A and the second A^{-1}.
The bracket uses delta=-A^2-A^{-2} and <unknot>=1.

This verifies the state-sum arithmetic for the supplied PD codes. It does
not independently certify that those codes were transcribed correctly
from the source figures.
"""
from __future__ import annotations

from collections import defaultdict
from itertools import product
from math import comb
from typing import Iterable

PD = tuple[tuple[int, int, int, int], ...]
Laurent = dict[int, int]

INITIAL: PD = (
    (12, 7, 13, 8),
    (6, 13, 7, 10),
    (2, 12, 3, 11),
    (10, 2, 11, 1),
    (5, 8, 6, 9),
    (9, 4, 0, 5),
    (3, 0, 4, 1),
)
CLAIMED_FIXED_CLASP: PD = (
    (12, 7, 13, 8),
    (6, 13, 7, 10),
    (2, 12, 3, 11),
    (10, 2, 11, 1),
    (8, 6, 9, 5),
    (9, 4, 0, 5),
    (3, 0, 4, 1),
)
ACTUAL_PICTURED_ENDPOINT: PD = (
    (7, 12, 8, 13),
    (11, 6, 12, 7),
    (13, 3, 10, 2),
    (1, 11, 2, 10),
    (8, 6, 9, 5),
    (9, 4, 0, 5),
    (3, 0, 4, 1),
)


def validate_pd(pd: PD) -> None:
    occurrences: dict[int, int] = defaultdict(int)
    for crossing in pd:
        if len(crossing) != 4:
            raise ValueError("Every crossing must have four ports")
        for edge in crossing:
            occurrences[edge] += 1
    if any(count != 2 for count in occurrences.values()):
        raise ValueError("Every edge label must occur exactly twice")


def component_count(pd: PD, state: tuple[int, ...]) -> int:
    """Count circles after smoothing, using connected components of 2-regular graph."""
    occurrences: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for ci, crossing in enumerate(pd):
        for pi, edge in enumerate(crossing):
            occurrences[edge].append((ci, pi))

    adjacency: dict[tuple[int, int], list[tuple[int, int]]] = defaultdict(list)
    for endpoints in occurrences.values():
        if len(endpoints) != 2:
            raise ValueError("Invalid edge incidence")
        a, b = endpoints
        adjacency[a].append(b)
        adjacency[b].append(a)

    for ci, crossing in enumerate(pd):
        if state[ci] == 0:
            pairs = ((0, 1), (2, 3))
        else:
            pairs = ((1, 2), (3, 0))
        for i, j in pairs:
            a, b = (ci, i), (ci, j)
            adjacency[a].append(b)
            adjacency[b].append(a)

    seen: set[tuple[int, int]] = set()
    circles = 0
    for start in adjacency:
        if start in seen:
            continue
        circles += 1
        stack = [start]
        seen.add(start)
        while stack:
            node = stack.pop()
            for neighbour in adjacency[node]:
                if neighbour not in seen:
                    seen.add(neighbour)
                    stack.append(neighbour)
    if any(len(neighbours) != 2 for neighbours in adjacency.values()):
        raise AssertionError("Smoothing graph is not 2-regular")
    return circles


def bracket(pd: PD) -> Laurent:
    validate_pd(pd)
    result: Laurent = defaultdict(int)
    n = len(pd)
    for state in product((0, 1), repeat=n):
        circles = component_count(pd, state)
        # A-smoothing contributes A; B-smoothing contributes A^{-1}.
        exponent = n - 2 * sum(state)
        delta_power = circles - 1
        for j in range(delta_power + 1):
            result[exponent + 2 * j - 2 * (delta_power - j)] += (
                (-1) ** delta_power * comb(delta_power, j)
            )
    return {e: c for e, c in sorted(result.items()) if c}


def span(poly: Laurent) -> int:
    return max(poly) - min(poly)


def main() -> None:
    results = {
        "initial": bracket(INITIAL),
        "claimed_fixed_clasp": bracket(CLAIMED_FIXED_CLASP),
        "actual_pictured_endpoint": bracket(ACTUAL_PICTURED_ENDPOINT),
    }
    expected = {
        "initial": {-15: 1, -11: -1, -7: 2, -3: -1, 1: 2, 5: -1},
        "claimed_fixed_clasp": {-5: 1, -1: 1},
        "actual_pictured_endpoint": {-9: 1, -5: -1, -1: 2, 3: -1, 7: 2, 11: -1},
    }
    for name, polynomial in results.items():
        assert polynomial == expected[name], (name, polynomial)
        print(f"{name}: {polynomial}; span={span(polynomial)}")
    assert span(results["initial"]) == 20
    assert span(results["claimed_fixed_clasp"]) == 4
    assert results["actual_pictured_endpoint"] == {
        exponent + 6: coefficient
        for exponent, coefficient in results["initial"].items()
    }


if __name__ == "__main__":
    main()

# Audit status: arithmetic reproduced from the three supplied PD codes.
