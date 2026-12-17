#!/usr/bin/env python3
"""AH.7.439: normalize residual incidence by support-edge pair exposure."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH435 = load(
    "ah7435_for_439", "verify_stage583cz3ah7_435_nonzero_pair_decomposition.py"
)
AH436 = load(
    "ah7436_for_439", "verify_stage583cz3ah7_436_pair_incidence_support.py"
)
AH437 = load(
    "ah7437_for_439", "verify_stage583cz3ah7_437_edge_residual_incidence.py"
)


def normalized_edge_rates(edge_profiles):
    result = []
    for row in edge_profiles:
        exposure = row["pair_incidence"]
        if exposure <= 0:
            raise ValueError("pair incidence must be positive")
        result.append({
            **row,
            "nonzero_scenarios_per_pair": row["nonzero_scenario_incidence"] / exposure,
            "cost_residuals_per_pair": row["cost_nonzero_incidence"] / exposure,
            "secondary_residuals_per_pair": row["secondary_nonzero_incidence"] / exposure,
            "directional_rates_per_pair": {
                direction: count / exposure
                for direction, count in sorted(
                    row["directional_nonzero_incidence"].items()
                )
            },
        })
    return result


def summarize_component_rates(normalized_profiles, components):
    by_edge = {tuple(row["edge"]): row for row in normalized_profiles}
    seen = set()
    summaries = []
    for index, component in enumerate(components, start=1):
        edges = [tuple(edge) for edge in component["edge_nodes"]]
        if seen.intersection(edges):
            raise ValueError("components must be disjoint")
        seen.update(edges)
        missing = [edge for edge in edges if edge not in by_edge]
        if missing:
            raise ValueError(f"component references unknown edges: {missing}")
        rows = [by_edge[edge] for edge in edges]
        exposure = sum(row["pair_incidence"] for row in rows)
        if exposure <= 0:
            raise ValueError("component exposure must be positive")
        scenario_total = sum(row["nonzero_scenario_incidence"] for row in rows)
        cost_total = sum(row["cost_nonzero_incidence"] for row in rows)
        secondary_total = sum(row["secondary_nonzero_incidence"] for row in rows)
        directions = sorted({
            direction for row in rows
            for direction in row["directional_nonzero_incidence"]
        })
        directional_totals = {
            direction: sum(
                row["directional_nonzero_incidence"].get(direction, 0)
                for row in rows
            )
            for direction in directions
        }
        summaries.append({
            "component": index,
            "edge_count": len(edges),
            "pair_incidence_exposure": exposure,
            "nonzero_scenario_incidence": scenario_total,
            "pooled_nonzero_rate": scenario_total / exposure,
            "mean_edge_nonzero_rate": sum(
                row["nonzero_scenarios_per_pair"] for row in rows
            ) / len(rows),
            "pooled_primary_rate": cost_total / exposure,
            "pooled_secondary_rate": secondary_total / exposure,
            "directional_pooled_rates": {
                direction: count / exposure
                for direction, count in directional_totals.items()
            },
            "edge_rates": [
                {
                    "edge": row["edge"],
                    "pair_incidence_exposure": row["pair_incidence"],
                    "nonzero_rate": row["nonzero_scenarios_per_pair"],
                    "primary_rate": row["cost_residuals_per_pair"],
                    "secondary_rate": row["secondary_residuals_per_pair"],
                }
                for row in rows
            ],
        })
    if seen != set(by_edge):
        raise ValueError("components must partition all support edges")
    return summaries


def verify():
    # Compute the certified AH.7.435 source once; downstream steps are pure transforms.
    prior = AH435.verify()
    support = AH436.support_structure(prior["profiles"])
    edge_profiles = AH437.edge_residual_profiles(prior["profiles"])
    normalized = normalized_edge_rates(edge_profiles)
    components = summarize_component_rates(
        normalized, support["support_graph_components"]
    )
    if sum(row["nonzero_scenario_incidence"] for row in components) != 30:
        raise AssertionError("expected 30 edge-attributed residual incidences")
    if sum(row["pair_incidence_exposure"] for row in components) != 16:
        raise AssertionError("expected 16 pair-edge exposures across eight pairs")
    return {
        "component_count": len(components),
        "support_edge_count": len(normalized),
        "pair_edge_exposure_total": sum(row["pair_incidence"] for row in normalized),
        "edge_profiles": normalized,
        "components": components,
        "normalization": (
            "Rates divide edge-attributed residual scenario counts by the number "
            "of distinct nonzero-residual pairs incident to that edge. Component "
            "pooled rates divide summed edge incidences by summed pair-edge "
            "exposures; mean-edge rates weight each support edge equally. These "
            "are descriptive exposure-normalized rates, not probabilities."
        ),
        "scope": (
            "Finite support graph and residual records from AH.7.435, with "
            "components and tree/chord classification relative to AH.421. "
            "No causal, inferential, universal, or topological-invariant claim."
        ),
    }


if __name__ == "__main__":
    print(verify())
