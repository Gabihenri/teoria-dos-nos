#!/usr/bin/env python3
"""AH.7.438: aggregate edge residual incidences by support component."""
import importlib.util
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH436 = load_module(
    "ah7436_for_438", "verify_stage583cz3ah7_436_pair_incidence_support.py"
)
AH437 = load_module(
    "ah7437_for_438", "verify_stage583cz3ah7_437_edge_residual_incidence.py"
)


def aggregate_by_component(edge_profiles, components):
    profile_by_edge = {tuple(row["edge"]): row for row in edge_profiles}
    seen = set()
    result = []

    for index, component in enumerate(components, start=1):
        edges = [tuple(edge) for edge in component["edge_nodes"]]
        if seen.intersection(edges):
            raise ValueError("support components must be disjoint")
        seen.update(edges)
        missing = [edge for edge in edges if edge not in profile_by_edge]
        if missing:
            raise ValueError(f"component references unknown support edges: {missing}")

        rows = [profile_by_edge[edge] for edge in edges]
        directions = Counter()
        for row in rows:
            directions.update(row["directional_nonzero_incidence"])

        result.append({
            "component": index,
            "support_edge_count": len(edges),
            "support_edges": [list(edge) for edge in edges],
            "pair_incidence_sum": sum(row["pair_incidence"] for row in rows),
            "nonzero_scenario_incidence": sum(
                row["nonzero_scenario_incidence"] for row in rows
            ),
            "cost_nonzero_incidence": sum(
                row["cost_nonzero_incidence"] for row in rows
            ),
            "secondary_nonzero_incidence": sum(
                row["secondary_nonzero_incidence"] for row in rows
            ),
            "directional_nonzero_incidence": dict(sorted(directions.items())),
            "tree_edge_count": sum(row["kind"] == "tree" for row in rows),
            "chord_edge_count": sum(row["kind"] == "chord" for row in rows),
        })

    if seen != set(profile_by_edge):
        raise ValueError("support components do not partition the edge profiles")
    return result


def verify():
    # Reuse the expensive AH.7.435 source computation exactly once.
    prior = AH436.AH435.verify()
    support = AH436.support_structure(prior["profiles"])
    edge_profiles = AH437.edge_residual_profiles(prior["profiles"])
    kind_by_edge = {
        tuple(row["edge"]): row["kind"]
        for row in support["edge_incidence_counts"]
    }
    enriched_profiles = [
        {**row, "kind": kind_by_edge[tuple(row["edge"])]}
        for row in edge_profiles
    ]
    components = aggregate_by_component(
        enriched_profiles, support["support_graph_components"]
    )
    if sum(row["nonzero_scenario_incidence"] for row in components) != 30:
        raise AssertionError("expected 30 edge-attributed scenario incidences")
    expected_primary = 2 * sum(
        profile["cost_nonzero_count"] for profile in prior["profiles"]
    )
    expected_secondary = 2 * sum(
        profile["secondary_nonzero_count"] for profile in prior["profiles"]
    )
    if sum(row["cost_nonzero_incidence"] for row in components) != expected_primary:
        raise AssertionError("primary-cost incidence total is not conserved from AH.7.435")
    if sum(row["secondary_nonzero_incidence"] for row in components) != expected_secondary:
        raise AssertionError("secondary incidence total is not conserved from AH.7.435")
    return {
        "component_count": len(components),
        "components": components,
        "global_directional_incidence": {
            direction: sum(
                row["directional_nonzero_incidence"].get(direction, 0)
                for row in components
            )
            for direction in ("++", "+-", "-+", "--")
        },
        "interpretation": (
            "Component aggregation of edge-attributed nonzero residual scenarios. "
            "Each scenario is counted once at each participating edge; totals are "
            "incidence-weighted and are not counts of independent events. The "
            "components and tree/chord labels are defined by AH.7.436 relative to "
            "the AH.421 baseline. Descriptive finite-sample result only."
        ),
    }

if __name__ == "__main__":
    print(verify())
