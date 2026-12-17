#!/usr/bin/env python3
"""AH.7.437: edge-level weighted incidence of nonzero scalar residuals."""
import importlib.util
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7435_for_437", HERE / "verify_stage583cz3ah7_435_nonzero_pair_decomposition.py"
)
AH435 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH435)


def edge_residual_profiles(pair_profiles):
    grouped = defaultdict(list)
    for profile in pair_profiles:
        for row in profile["nonzero_records"]:
            for edge in profile["edges"]:
                grouped[tuple(edge)].append({
                    "pair": profile["edges"],
                    "direction": row["direction"],
                    "mst_cost_interaction": row["mst_cost_interaction"],
                    "secondary_interaction": row["secondary_interaction"],
                })

    result = []
    for edge, rows in sorted(grouped.items()):
        directions = Counter(row["direction"] for row in rows)
        result.append({
            "edge": list(edge),
            "pair_incidence": sum(
                1 for profile in pair_profiles
                if edge in [tuple(item) for item in profile["edges"]]
            ),
            "nonzero_scenario_incidence": len(rows),
            "cost_nonzero_incidence": sum(
                row["mst_cost_interaction"] != 0 for row in rows
            ),
            "secondary_nonzero_incidence": sum(
                row["secondary_interaction"] != 0 for row in rows
            ),
            "directional_nonzero_incidence": dict(sorted(directions.items())),
            "distinct_partner_edges": sorted({
                tuple(pair_edge)
                for row in rows
                for pair_edge in row["pair"]
                if tuple(pair_edge) != edge
            }),
        })
    return result


def verify():
    prior = AH435.verify()
    profiles = edge_residual_profiles(prior["profiles"])
    if len(profiles) != 7:
        raise AssertionError("expected seven support edges from AH.7.436")
    if sum(row["nonzero_scenario_incidence"] for row in profiles) != 30:
        raise AssertionError("each of the 15 nonzero pair scenarios must be incident to two edges")
    return {
        "distinct_support_edges": len(profiles),
        "nonzero_pair_scenarios": prior["nonzero_scenarios"],
        "edge_profiles": profiles,
        "scope": (
            "Each nonzero pair scenario is attributed to both participating edges. "
            "Counts are incidence-weighted, not independent events or probabilities. "
            "Finite descriptive computation relative to the AH.421 graph only."
        ),
    }


if __name__ == "__main__":
    print(verify())
