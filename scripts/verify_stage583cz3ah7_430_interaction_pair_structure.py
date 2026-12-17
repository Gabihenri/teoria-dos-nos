#!/usr/bin/env python3
"""AH.7.430: structural localization of nonzero scalar interaction pairs."""
import importlib.util
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7429", HERE / "verify_stage583cz3ah7_429_interaction_residuals.py"
)
AH429 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH429)

BASE_TREE = {
    (0, 2), (1, 3), (2, 3), (2, 4), (2, 7), (4, 5), (6, 7)
}


def classify_pair_structure(edges, base_tree=BASE_TREE):
    edge_a, edge_b = [tuple(sorted(edge)) for edge in edges]
    shared = sorted(set(edge_a) & set(edge_b))
    tree_count = int(edge_a in base_tree) + int(edge_b in base_tree)
    if tree_count == 2:
        tree_class = "two_baseline_tree_edges"
    elif tree_count == 1:
        tree_class = "one_tree_one_external"
    else:
        tree_class = "two_external_edges"
    return {
        "shared_endpoints": shared,
        "incident": bool(shared),
        "baseline_tree_edge_count": tree_count,
        "tree_class": tree_class,
    }


def verify():
    result = AH429.verify()
    grouped = defaultdict(list)
    for row in result["records"]:
        if row["mst_cost_interaction"] != 0 or row["secondary_interaction"] != 0:
            key = tuple(tuple(edge) for edge in row["edges"])
            grouped[key].append(row)

    pair_rows = []
    for edges, rows in sorted(grouped.items()):
        structure = classify_pair_structure(edges)
        pair_rows.append({
            "edges": [list(edge) for edge in edges],
            **structure,
            "nonzero_scenarios": len(rows),
            "cost_nonzero_scenarios": sum(r["mst_cost_interaction"] != 0 for r in rows),
            "secondary_nonzero_scenarios": sum(r["secondary_interaction"] != 0 for r in rows),
            "residual_pairs": sorted({
                (r["mst_cost_interaction"], r["secondary_interaction"])
                for r in rows
            }),
        })

    classes = Counter(row["tree_class"] for row in pair_rows)
    incidence = Counter("incident" if row["incident"] else "disjoint" for row in pair_rows)
    endpoint_multiplicity = Counter(
        endpoint for row in pair_rows for endpoint in row["shared_endpoints"]
    )
    return {
        "valid_scenarios": result["valid_scenarios"],
        "nonzero_scenarios": sum(len(rows) for rows in grouped.values()),
        "distinct_nonzero_pairs": len(pair_rows),
        "pair_tree_class_counts": dict(sorted(classes.items())),
        "pair_incidence_counts": dict(sorted(incidence.items())),
        "shared_endpoint_frequency": dict(sorted(endpoint_multiplicity.items())),
        "pairs": pair_rows,
        "scope": (
            "Structural classification of pairs with nonzero scalar residuals, "
            "using endpoint incidence and membership in the fixed AH.421 baseline "
            "tree. This is a finite-graph descriptive result, not a causal or "
            "topological invariant."
        ),
    }


if __name__ == "__main__":
    print(verify())
