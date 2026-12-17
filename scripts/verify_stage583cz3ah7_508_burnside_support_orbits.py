#!/usr/bin/env python3
"""AH.7.508: Burnside formula for support-orbit counts in AH.506."""
import importlib.util
import itertools
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7504", HERE / "verify_stage583cz3ah7_504_s3_boundary_census.py"
)
AH504 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH504)
PERMS = list(itertools.permutations(range(3)))


def permute(point, p):
    return tuple(point[i] for i in p)


def stabilizer(rep):
    return [p for p in PERMS if permute(rep[:3], p) == rep[:3]]


def burnside_orbit_count(support, group):
    fixed_counts = [sum(permute(point, p) == point for point in support)
                    for p in group]
    numerator = sum(fixed_counts)
    if numerator % len(group):
        raise AssertionError("Burnside sum is not divisible by group order")
    return numerator // len(group), fixed_counts


def verify():
    joint, total = AH504.build_three_boundary_histograms()
    representatives = sorted({tuple(sorted(sig[:3])) + (sig[3],)
                              for sig in joint})
    rows = []
    sum_orbits = 0
    sum_support = 0
    for rep in representatives:
        hist = joint[rep]
        support = set(hist)
        group = stabilizer(rep)
        count, fixed = burnside_orbit_count(support, group)
        canonical_orbits = {min({permute(point, p) for p in group})
                            for point in support}
        if count != len(canonical_orbits):
            raise AssertionError(f"Burnside mismatch for {rep}")
        for point in support:
            for p in group:
                image = permute(point, p)
                if hist.get(image) != hist[point]:
                    raise AssertionError("Multiplicity is not constant on an orbit")
        rows.append({
            "representative": list(rep),
            "stabilizer_order": len(group),
            "support_size": len(support),
            "fixed_support_counts_by_group_element": fixed,
            "burnside_orbit_count": count,
            "canonical_orbit_count": len(canonical_orbits),
        })
        sum_orbits += count
        sum_support += len(support)
    if sum_orbits != 187:
        raise AssertionError(f"Expected AH.506 total 187, got {sum_orbits}")
    if sum_support != 486:
        raise AssertionError(f"Expected AH.505 representative support 486, got {sum_support}")
    return {
        "valid_directed_exchanges": total,
        "representatives": rows,
        "total_ah505_representative_terms": sum_support,
        "total_ah506_stabilizer_orbits": sum_orbits,
        "exact_burnside_match": True,
        "scope": "Burnside count of support orbits for four finite histogram representatives; not a knot/link invariant.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(verify(), sort_keys=True))
