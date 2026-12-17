#!/usr/bin/env python3
"""AH.7.433: directional decomposition of interaction residuals by pair geometry."""
import importlib.util
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH429 = _load("ah7429_for_433", "verify_stage583cz3ah7_429_interaction_residuals.py")
AH432 = _load("ah7432_for_433", "verify_stage583cz3ah7_432_cycle_position_profiles.py")


def normalize_pair(edges):
    return tuple(sorted(tuple(sorted(edge)) for edge in edges))


def direction_label(deltas):
    a, b = deltas
    return ("+" if a > 0 else "-") + ("+" if b > 0 else "-")


def geometry_key(geometry):
    if geometry["type"] == "chord_tree":
        return (
            "chord_tree",
            geometry["fundamental_cycle_length"],
            geometry["tree_edge_position_from_chord_endpoint"],
            geometry["distance_to_nearest_chord_endpoint"],
        )
    return ("tree_tree", geometry["minimum_endpoint_tree_distance"])


def build_directional_profiles(residual_records, geometry_result):
    """Join all valid scenarios for the eight AH.7.432 pairs, including zero residuals."""
    geometry_by_pair = {
        normalize_pair(row["edges"]): row
        for row in geometry_result["pairs"]
    }
    grouped = defaultdict(list)
    for row in residual_records:
        key = normalize_pair(row["edges"])
        if key not in geometry_by_pair:
            continue
        geometry = geometry_by_pair[key]
        grouped[key].append({
            "edges": [list(edge) for edge in key],
            "deltas": list(row["deltas"]),
            "direction": direction_label(row["deltas"]),
            "mst_cost_interaction": row["mst_cost_interaction"],
            "secondary_interaction": row["secondary_interaction"],
            "geometry": geometry_key(geometry),
        })

    pair_profiles = []
    geometry_groups = defaultdict(list)
    for pair in sorted(grouped):
        rows = sorted(grouped[pair], key=lambda r: tuple(r["deltas"]))
        geometry = geometry_by_pair[pair]
        nonzero = [
            row for row in rows
            if row["mst_cost_interaction"] != 0 or row["secondary_interaction"] != 0
        ]
        profile = {
            "edges": [list(edge) for edge in pair],
            "geometry": geometry_key(geometry),
            "valid_direction_scenarios": len(rows),
            "nonzero_direction_scenarios": len(nonzero),
            "zero_direction_scenarios": len(rows) - len(nonzero),
            "directional_scenarios": rows,
        }
        pair_profiles.append(profile)
        geometry_groups[geometry_key(geometry)].extend(rows)

    geometry_summaries = []
    for key, rows in sorted(geometry_groups.items(), key=lambda item: repr(item[0])):
        cost = [r["mst_cost_interaction"] for r in rows]
        secondary = [r["secondary_interaction"] for r in rows]
        directions = Counter(r["direction"] for r in rows)
        nonzero = sum(
            r["mst_cost_interaction"] != 0 or r["secondary_interaction"] != 0
            for r in rows
        )
        geometry_summaries.append({
            "geometry": key,
            "scenario_count": len(rows),
            "direction_counts": dict(sorted(directions.items())),
            "nonzero_scenarios": nonzero,
            "zero_scenarios": len(rows) - nonzero,
            "mst_cost_residual_range": [min(cost), max(cost)] if cost else None,
            "secondary_residual_range": [min(secondary), max(secondary)] if secondary else None,
        })

    return {
        "selected_pairs": len(pair_profiles),
        "valid_scenarios": sum(p["valid_direction_scenarios"] for p in pair_profiles),
        "pair_profiles": pair_profiles,
        "geometry_summaries": geometry_summaries,
        "scope": (
            "Exact directional cross-tabulation of the four signed +/-1 perturbation "
            "directions for the eight pairs selected by nonzero scalar residuals in "
            "AH.7.429. Descriptive finite-sample analysis only; no causal, probabilistic, "
            "topological, or general graph-theoretic claim is inferred."
        ),
    }


def verify():
    # AH.432.verify() re-runs AH.429 internally. Build the same geometry
    # directly from the already-computed residual records to avoid duplicate
    # exhaustive enumeration in this workflow.
    residuals = AH429.verify()
    selected_pairs = {
        normalize_pair(row["edges"])
        for row in residuals["records"]
        if row["mst_cost_interaction"] != 0 or row["secondary_interaction"] != 0
    }
    geometry = {
        "pairs": [
            {
                "edges": [list(edge) for edge in pair],
                **AH432.pair_geometry(pair),
            }
            for pair in sorted(selected_pairs)
        ]
    }
    return build_directional_profiles(residuals["records"], geometry)


if __name__ == "__main__":
    result = verify()
    print({
        "selected_pairs": result["selected_pairs"],
        "valid_scenarios": result["valid_scenarios"],
        "geometry_summaries": result["geometry_summaries"],
        "pair_profiles": [
            {
                "edges": row["edges"],
                "geometry": row["geometry"],
                "valid_direction_scenarios": row["valid_direction_scenarios"],
                "nonzero_direction_scenarios": row["nonzero_direction_scenarios"],
                "directional_residuals": [
                    {
                        "direction": item["direction"],
                        "mst_cost_interaction": item["mst_cost_interaction"],
                        "secondary_interaction": item["secondary_interaction"],
                    }
                    for item in row["directional_scenarios"]
                ],
            }
            for row in result["pair_profiles"]
        ],
        "scope": result["scope"],
    })
