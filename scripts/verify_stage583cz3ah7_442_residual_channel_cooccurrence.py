#!/usr/bin/env python3
"""AH.7.442: co-occurrence and exclusivity of primary/secondary residual channels."""
import importlib.util
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7429_for_442", HERE / "verify_stage583cz3ah7_429_interaction_residuals.py"
)
AH429 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH429)


def pair_key(edges):
    return tuple(sorted(tuple(sorted(edge)) for edge in edges))


def classify_channels(records):
    counts = Counter()
    by_pair = defaultdict(Counter)
    by_direction = defaultdict(Counter)
    for row in records:
        primary = row["mst_cost_interaction"] != 0
        secondary = row["secondary_interaction"] != 0
        if primary and secondary:
            state = "both"
        elif primary:
            state = "primary_only"
        elif secondary:
            state = "secondary_only"
        else:
            state = "neither"
        counts[state] += 1
        by_pair[pair_key(row["edges"])][state] += 1
        direction = "".join("+" if d > 0 else "-" for d in row["deltas"])
        by_direction[direction][state] += 1

    total = len(records)
    primary = counts["primary_only"] + counts["both"]
    secondary = counts["secondary_only"] + counts["both"]
    union = counts["primary_only"] + counts["secondary_only"] + counts["both"]
    return {
        "scenario_count": total,
        "state_counts": {key: counts[key] for key in
                         ("neither", "primary_only", "secondary_only", "both")},
        "primary_nonzero_scenarios": primary,
        "secondary_nonzero_scenarios": secondary,
        "union_nonzero_scenarios": union,
        "intersection_nonzero_scenarios": counts["both"],
        "primary_rate": primary / total if total else None,
        "secondary_rate": secondary / total if total else None,
        "union_rate": union / total if total else None,
        "pair_profiles": [
            {"edges": [list(edge) for edge in key],
             "state_counts": {state: by_pair[key][state] for state in
                              ("neither", "primary_only", "secondary_only", "both")}}
            for key in sorted(by_pair)
        ],
        "direction_profiles": {
            direction: {state: by_direction[direction][state] for state in
                        ("neither", "primary_only", "secondary_only", "both")}
            for direction in sorted(by_direction)
        },
        "conservation": (
            counts["neither"] + counts["primary_only"] +
            counts["secondary_only"] + counts["both"] == total
            and primary + secondary - counts["both"] == union
        ),
        "interpretation": (
            "Primary and secondary residual channels are overlapping indicators, "
            "not mutually exclusive event classes. The intersection is counted "
            "once in the union. All quantities describe the finite AH.7.429 census."
        ),
    }


def verify():
    source = AH429.verify()
    result = classify_channels(source["records"])
    if result["scenario_count"] != 578 or result["union_nonzero_scenarios"] != 15:
        raise AssertionError("channel partition does not conserve AH.7.429 census")
    if result["primary_nonzero_scenarios"] != 3:
        raise AssertionError("primary channel count differs from AH.7.429")
    if result["secondary_nonzero_scenarios"] != 14:
        raise AssertionError("secondary channel count differs from AH.7.429")
    if not result["conservation"]:
        raise AssertionError("channel inclusion-exclusion identity failed")
    return result


if __name__ == "__main__":
    print(verify())
