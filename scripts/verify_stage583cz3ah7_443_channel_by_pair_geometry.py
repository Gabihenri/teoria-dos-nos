#!/usr/bin/env python3
"""AH.7.443: cross-tabulate residual channels against pair geometry."""
import importlib.util
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH429 = load("ah7429_for_443", "verify_stage583cz3ah7_429_interaction_residuals.py")
AH434 = load("ah7434_for_443", "verify_stage583cz3ah7_434_full_directional_census.py")


CLASSES = ("tree_tree", "chord_tree", "chord_chord")
STATES = ("neither", "primary_only", "secondary_only", "both")


def cross_tabulate(records, geometry_fn):
    table = {kind: Counter() for kind in CLASSES}
    pair_sets = {kind: set() for kind in CLASSES}
    for row in records:
        pair = tuple(sorted(tuple(sorted(edge)) for edge in row["edges"]))
        kind = geometry_fn(pair)["type"]
        if kind not in table:
            raise AssertionError(f"unknown pair geometry: {kind}")
        primary = row["mst_cost_interaction"] != 0
        secondary = row["secondary_interaction"] != 0
        state = ("both" if primary and secondary else
                 "primary_only" if primary else
                 "secondary_only" if secondary else "neither")
        table[kind][state] += 1
        pair_sets[kind].add(pair)

    result = {}
    for kind in CLASSES:
        counts = {state: table[kind][state] for state in STATES}
        total = sum(counts.values())
        primary = counts["primary_only"] + counts["both"]
        secondary = counts["secondary_only"] + counts["both"]
        union = counts["primary_only"] + counts["secondary_only"] + counts["both"]
        result[kind] = {
            "pair_count": len(pair_sets[kind]),
            "scenario_count": total,
            "state_counts": counts,
            "primary_nonzero_scenarios": primary,
            "secondary_nonzero_scenarios": secondary,
            "union_nonzero_scenarios": union,
            "primary_rate": primary / total if total else None,
            "secondary_rate": secondary / total if total else None,
            "union_rate": union / total if total else None,
        }
    return result


def verify():
    source = AH429.verify()
    result = cross_tabulate(source["records"], AH434.pair_geometry)
    expected = {
        "tree_tree": (21, 72, 6),
        "chord_tree": (77, 286, 9),
        "chord_chord": (55, 220, 0),
    }
    for kind, (pairs, scenarios, residuals) in expected.items():
        row = result[kind]
        if (row["pair_count"], row["scenario_count"], row["union_nonzero_scenarios"]) != (
            pairs, scenarios, residuals
        ):
            raise AssertionError(f"{kind} cross-tab mismatch: {row}")
        if sum(row["state_counts"].values()) != scenarios:
            raise AssertionError(f"{kind} channel states do not partition scenarios")
    if sum(row["scenario_count"] for row in result.values()) != 578:
        raise AssertionError("geometry classes do not conserve 578 scenarios")
    if sum(row["union_nonzero_scenarios"] for row in result.values()) != 15:
        raise AssertionError("geometry classes do not conserve 15 residual scenarios")
    return {
        "classes": result,
        "scenario_count": sum(row["scenario_count"] for row in result.values()),
        "union_nonzero_scenarios": sum(row["union_nonzero_scenarios"] for row in result.values()),
        "interpretation": (
            "Exact finite-census cross-tabulation. Channel states are mutually exclusive "
            "within a scenario; marginal primary and secondary counts overlap when state "
            "is both. Rates are descriptive and conditional on fixed base tree AH.421."
        ),
    }


if __name__ == "__main__":
    print(verify())
