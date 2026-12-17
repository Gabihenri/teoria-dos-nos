#!/usr/bin/env python3
"""AH.7.440: compare residual incidence across edge-pair geometry classes."""
import importlib.util
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH429 = load(
    "ah7429_for_440", "verify_stage583cz3ah7_429_interaction_residuals.py"
)
AH434 = load(
    "ah7434_for_440", "verify_stage583cz3ah7_434_full_directional_census.py"
)


def pair_key(edges):
    return tuple(sorted(tuple(sorted(edge)) for edge in edges))


def classify_by_pair_type(records):
    grouped = defaultdict(list)
    for row in records:
        key = pair_key(row["edges"])
        geometry = AH434.pair_geometry(key)
        grouped[geometry["type"]].append(row)

    summaries = []
    for pair_type in ("tree_tree", "chord_tree", "chord_chord"):
        rows = grouped.get(pair_type, [])
        if not rows:
            summaries.append({
                "pair_type": pair_type,
                "valid_scenarios": 0,
                "nonzero_scenarios": 0,
                "nonzero_rate": None,
                "primary_nonzero_scenarios": 0,
                "secondary_nonzero_scenarios": 0,
                "directional_nonzero_scenarios": {},
                "distinct_pairs": 0,
                "pairs_with_nonzero_residual": 0,
            })
            continue

        by_pair = defaultdict(list)
        directions = Counter()
        nonzero = []
        primary = 0
        secondary = 0
        for row in rows:
            key = pair_key(row["edges"])
            by_pair[key].append(row)
            is_nonzero = bool(
                row["mst_cost_interaction"] or row["secondary_interaction"]
            )
            if is_nonzero:
                nonzero.append(row)
                directions[AH434.direction_label(row["deltas"])] += 1
            primary += row["mst_cost_interaction"] != 0
            secondary += row["secondary_interaction"] != 0

        summaries.append({
            "pair_type": pair_type,
            "valid_scenarios": len(rows),
            "nonzero_scenarios": len(nonzero),
            "nonzero_rate": len(nonzero) / len(rows),
            "primary_nonzero_scenarios": primary,
            "primary_rate": primary / len(rows),
            "secondary_nonzero_scenarios": secondary,
            "secondary_rate": secondary / len(rows),
            "directional_nonzero_scenarios": dict(sorted(directions.items())),
            "distinct_pairs": len(by_pair),
            "pairs_with_nonzero_residual": sum(
                any(r["mst_cost_interaction"] or r["secondary_interaction"] for r in pair_rows)
                for pair_rows in by_pair.values()
            ),
            "pair_level_rates": [
                {
                    "edges": [list(edge) for edge in key],
                    "valid_scenarios": len(pair_rows),
                    "nonzero_scenarios": sum(
                        bool(r["mst_cost_interaction"] or r["secondary_interaction"])
                        for r in pair_rows
                    ),
                }
                for key, pair_rows in sorted(by_pair.items())
            ],
        })
    return summaries


def verify():
    census = AH429.verify()
    summaries = classify_by_pair_type(census["records"])
    totals = {
        "valid_scenarios": sum(row["valid_scenarios"] for row in summaries),
        "nonzero_scenarios": sum(row["nonzero_scenarios"] for row in summaries),
        "distinct_pairs": sum(row["distinct_pairs"] for row in summaries),
        "pairs_with_nonzero_residual": sum(
            row["pairs_with_nonzero_residual"] for row in summaries
        ),
    }
    if totals != {
        "valid_scenarios": 578,
        "nonzero_scenarios": 15,
        "distinct_pairs": 153,
        "pairs_with_nonzero_residual": 8,
    }:
        raise AssertionError(f"pair-type partition failed conservation checks: {totals}")
    by_type = {row["pair_type"]: row for row in summaries}
    if by_type["chord_chord"]["nonzero_scenarios"] != 0:
        raise AssertionError("AH.7.434 reports no nonzero residual in chord-chord pairs")
    return {
        "totals": totals,
        "pair_type_summaries": summaries,
        "interpretation": (
            "Rates use all valid perturbation scenarios in each pair class as "
            "denominator. Primary and secondary channel counts can overlap when "
            "both residuals are nonzero in one scenario; they are not additive "
            "partitions. Pair-level rates are included to expose concentration "
            "within each class. Descriptive finite-census result only."
        ),
        "scope": (
            "Exact +/-1 two-edge perturbation census of the fixed AH.421 graph. "
            "Pair classes are defined by membership in the AH.421 baseline tree. "
            "No causal, probabilistic, universal, or topological-invariant claim."
        ),
    }


if __name__ == "__main__":
    print(verify())
