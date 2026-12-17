#!/usr/bin/env python3
"""AH.7.507: exact orbit-size laws for coordinate stabilizers in S3."""
from itertools import permutations


def orbit(point, subgroup):
    return {tuple(point[i] for i in p) for p in subgroup}


def classify_stabilizer(signature):
    target = tuple(signature[:3])
    return [p for p in permutations(range(3))
            if tuple(target[i] for i in p) == target]


def verify():
    signatures = [(0, 0, 0, 6), (0, 0, 1, 5),
                  (0, 1, 1, 4), (1, 1, 1, 3)]
    rows = []
    for sig in signatures:
        subgroup = classify_stabilizer(sig)
        if len(subgroup) not in (2, 6):
            raise AssertionError("Unexpected stabilizer order")
        seen_sizes = set()
        for point in __import__("itertools").product(range(4), repeat=3):
            size = len(orbit(point, subgroup))
            if len(subgroup) == 6:
                expected = (1 if point[0] == point[1] == point[2]
                            else 3 if len(set(point)) == 2 else 6)
            else:
                equal_pair = next(
                    (i, j) for i in range(3)
                    for j in range(i + 1, 3)
                    if sig[i] == sig[j]
                )
                expected = 1 if point[equal_pair[0]] == point[equal_pair[1]] else 2
            if size != expected:
                raise AssertionError(
                    f"Orbit-size law failed for {sig}, {point}: {size}!={expected}"
                )
            seen_sizes.add(size)
        rows.append({
            "signature_representative": list(sig),
            "stabilizer_order": len(subgroup),
            "orbit_sizes_observed": sorted(seen_sizes),
            "orbit_size_law": (
                "1 if x=y=z; 3 if exactly two coordinates equal; 6 if all distinct"
                if len(subgroup) == 6 else
                "1 if the coordinates exchanged by the transposition are equal; 2 otherwise"
            ),
        })
    return {
        "representatives": rows,
        "tested_points_per_representative": 64,
        "total_exact_checks": 256,
        "scope": "Finite group-action identity for the four canonical binary signatures; independent of knot/link topology.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(verify(), sort_keys=True))
