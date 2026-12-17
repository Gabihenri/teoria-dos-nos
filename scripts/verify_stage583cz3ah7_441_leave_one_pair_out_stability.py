#!/usr/bin/env python3
"""AH.7.441: finite-census leave-one-pair-out stability analysis."""
import importlib.util
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH429 = load(
    "ah7429_for_441", "verify_stage583cz3ah7_429_interaction_residuals.py"
)
AH434 = load(
    "ah7434_for_441", "verify_stage583cz3ah7_434_full_directional_census.py"
)


def normalized_pair(edges):
    return tuple(sorted(tuple(sorted(edge)) for edge in edges))


def leave_one_pair_out(records, geometry_fn):
    pairs = {}
    for row in records:
        key = normalized_pair(row["edges"])
        entry = pairs.setdefault(key, {
            "pair": [list(edge) for edge in key],
            "pair_type": geometry_fn(key)["type"],
            "valid_scenarios": 0,
            "nonzero_scenarios": 0,
            "primary_nonzero_scenarios": 0,
            "secondary_nonzero_scenarios": 0,
        })
        entry["valid_scenarios"] += 1
        primary = row["mst_cost_interaction"] != 0
        secondary = row["secondary_interaction"] != 0
        entry["primary_nonzero_scenarios"] += int(primary)
        entry["secondary_nonzero_scenarios"] += int(secondary)
        entry["nonzero_scenarios"] += int(primary or secondary)

    def rate(entries, numerator, denominator):
        den = sum(item[denominator] for item in entries)
        return sum(item[numerator] for item in entries) / den if den else None

    all_pairs = list(pairs.values())
    classes = ("tree_tree", "chord_tree", "chord_chord")
    summaries = []
    for pair_type in classes:
        subset = [item for item in all_pairs if item["pair_type"] == pair_type]
        valid = sum(item["valid_scenarios"] for item in subset)
        nonzero = sum(item["nonzero_scenarios"] for item in subset)
        full_rate = nonzero / valid if valid else None
        loo = []
        for removed in subset:
            retained = [item for item in subset if item is not removed]
            loo.append({
                "omitted_pair": removed["pair"],
                "rate": rate(retained, "nonzero_scenarios", "valid_scenarios"),
            })
        finite_rates = [item["rate"] for item in loo if item["rate"] is not None]
        summaries.append({
            "pair_type": pair_type,
            "pair_count": len(subset),
            "valid_scenarios": valid,
            "nonzero_scenarios": nonzero,
            "full_rate": full_rate,
            "leave_one_pair_out_min": min(finite_rates) if finite_rates else None,
            "leave_one_pair_out_max": max(finite_rates) if finite_rates else None,
            "leave_one_pair_out_range": (
                max(finite_rates) - min(finite_rates) if finite_rates else None
            ),
            "leave_one_pair_out_rates": loo,
            "pair_profiles": sorted(subset, key=lambda item: tuple(map(tuple, item["pair"]))),
        })

    global_valid = sum(item["valid_scenarios"] for item in all_pairs)
    global_nonzero = sum(item["nonzero_scenarios"] for item in all_pairs)
    global_loo = []
    for removed in all_pairs:
        retained = [item for item in all_pairs if item is not removed]
        global_loo.append({
            "omitted_pair": removed["pair"],
            "rate": rate(retained, "nonzero_scenarios", "valid_scenarios"),
        })
    global_rates = [item["rate"] for item in global_loo if item["rate"] is not None]

    return {
        "distinct_pairs": len(all_pairs),
        "valid_scenarios": global_valid,
        "nonzero_scenarios": global_nonzero,
        "global_full_rate": global_nonzero / global_valid if global_valid else None,
        "global_leave_one_pair_out_min": min(global_rates) if global_rates else None,
        "global_leave_one_pair_out_max": max(global_rates) if global_rates else None,
        "global_leave_one_pair_out_range": (
            max(global_rates) - min(global_rates) if global_rates else None
        ),
        "global_leave_one_pair_out_rates": global_loo,
        "class_summaries": summaries,
        "interpretation": (
            "Each deletion removes all valid directional scenarios for exactly one "
            "edge pair. This is a deterministic sensitivity diagnostic on the "
            "finite census, not a confidence interval, bootstrap, probability "
            "model, or claim of out-of-sample stability."
        ),
    }


def verify():
    source = AH429.verify()
    result = leave_one_pair_out(source["records"], AH434.pair_geometry)
    totals = {
        "distinct_pairs": result["distinct_pairs"],
        "valid_scenarios": result["valid_scenarios"],
        "nonzero_scenarios": result["nonzero_scenarios"],
    }
    if totals != {
        "distinct_pairs": 153,
        "valid_scenarios": 578,
        "nonzero_scenarios": 15,
    }:
        raise AssertionError(f"leave-one-pair-out census mismatch: {totals}")
    if sum(row["pair_count"] for row in result["class_summaries"]) != 153:
        raise AssertionError("pair classes do not partition all 153 pairs")
    if sum(row["valid_scenarios"] for row in result["class_summaries"]) != 578:
        raise AssertionError("pair classes do not conserve all valid scenarios")
    return result


if __name__ == "__main__":
    print(verify())
