#!/usr/bin/env python3
"""AH.7.428: test non-separability of simultaneous two-edge perturbations."""
import importlib.util
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH425 = _load("ah7425", "verify_stage583cz3ah7_425_single_edge_sensitivity.py")
AH427 = _load("ah7427", "verify_stage583cz3ah7_427_two_edge_sensitivity.py")


def _signature(row):
    """Full lexicographic outcome, including multiplicities and selected trees."""
    trees = tuple(sorted(
        tuple(sorted(tuple(edge) for edge in tree))
        for tree in row["selected_trees"]
    ))
    return (
        row["mst_cost"],
        row["mst_count"],
        row["secondary_minimum"],
        row["secondary_minimizer_count"],
        trees,
    )


def classify_pair_outcome(pair_signature, isolated_a, isolated_b, baseline):
    """Classify the pair outcome against both matching isolated perturbations."""
    a, b, base = map(_signature, (isolated_a, isolated_b, baseline))
    if pair_signature == a and pair_signature == b:
        return "same_as_both_isolated"
    if pair_signature == a:
        return "matches_edge_a_only"
    if pair_signature == b:
        return "matches_edge_b_only"
    if pair_signature == base:
        return "cancellation_to_baseline"
    return "novel_combined_outcome"


def verify():
    single = AH425.verify()
    pair = AH427.verify()
    baseline = single["baseline"]

    isolated = {}
    for row in single["scenarios"]:
        edge = tuple(row["perturbed_edge"])
        isolated[(edge, row["delta"])] = row

    records = []
    for row in pair["scenario_outcomes"]:
        edge_a, edge_b = map(tuple, row["edges"])
        delta_a, delta_b = row["deltas"]
        single_a = isolated[(edge_a, delta_a)]
        single_b = isolated[(edge_b, delta_b)]
        signature = _signature(row)
        category = classify_pair_outcome(signature, single_a, single_b, baseline)
        records.append({
            "edges": [list(edge_a), list(edge_b)],
            "deltas": [delta_a, delta_b],
            "category": category,
            "pair_mst_cost": row["mst_cost"],
            "pair_mst_count": row["mst_count"],
            "pair_secondary_minimum": row["secondary_minimum"],
            "pair_secondary_minimizer_count": row["secondary_minimizer_count"],
            "isolated_a": {
                "mst_cost": single_a["mst_cost"],
                "mst_count": single_a["mst_count"],
                "secondary_minimum": single_a["secondary_minimum"],
                "selected_trees": single_a["selected_trees"],
            },
            "isolated_b": {
                "mst_cost": single_b["mst_cost"],
                "mst_count": single_b["mst_count"],
                "secondary_minimum": single_b["secondary_minimum"],
                "selected_trees": single_b["selected_trees"],
            },
            "pair_selected_trees": row["selected_trees"],
        })

    counts = Counter(row["category"] for row in records)
    pair_categories = Counter()
    for row in records:
        key = tuple(tuple(edge) for edge in row["edges"])
        if row["category"] != "same_as_both_isolated":
            pair_categories[key] += 1

    return {
        "candidate_scenarios": pair["candidate_scenarios"],
        "valid_scenarios": pair["valid_scenarios"],
        "excluded_scenarios": pair["excluded_scenarios"],
        "isolated_valid_scenarios": single["perturbation_scenarios"],
        "baseline": baseline,
        "classification_counts": dict(sorted(counts.items())),
        "nonseparable_scenarios": sum(
            counts[k] for k in (
                "matches_edge_a_only", "matches_edge_b_only",
                "cancellation_to_baseline", "novel_combined_outcome"
            )
        ),
        "novel_combined_scenarios": counts["novel_combined_outcome"],
        "cancellation_scenarios": counts["cancellation_to_baseline"],
        "distinct_pairs_with_nonseparable_outcome": len(pair_categories),
        "records": records,
        "scope": (
            "Comparison of the exact lexicographic MST outcome for every admissible "
            "two-edge +/-1 perturbation with the two corresponding single-edge "
            "perturbations, on this finite 8-vertex, 18-edge graph. A nonseparable "
            "outcome is not a probabilistic or topological invariant."
        ),
    }


if __name__ == "__main__":
    print(verify())
