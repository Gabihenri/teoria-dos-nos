#!/usr/bin/env python3
"""AH.7.429: baseline-centered interaction residuals for paired edge perturbations."""
import importlib.util
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7428", HERE / "verify_stage583cz3ah7_428_pairwise_synergy.py"
)
AH428 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH428)


def interaction_residual(pair_value, isolated_a, isolated_b, baseline):
    """Discrete second-difference: pair - isolated A - isolated B + baseline."""
    return pair_value - isolated_a - isolated_b + baseline


def summarize(values):
    counts = Counter(values)
    return {
        "counts": {str(k): counts[k] for k in sorted(counts)},
        "minimum": min(values) if values else None,
        "maximum": max(values) if values else None,
        "zero_count": counts[0],
        "positive_count": sum(v for k, v in counts.items() if k > 0),
        "negative_count": sum(v for k, v in counts.items() if k < 0),
    }


def verify():
    result = AH428.verify()
    baseline = result["baseline"]
    records = []
    for row in result["records"]:
        cost_residual = interaction_residual(
            row["pair_mst_cost"],
            row["isolated_a"]["mst_cost"],
            row["isolated_b"]["mst_cost"],
            baseline["mst_cost"],
        )
        secondary_residual = interaction_residual(
            row["pair_secondary_minimum"],
            row["isolated_a"]["secondary_minimum"],
            row["isolated_b"]["secondary_minimum"],
            baseline["secondary_minimum"],
        )
        records.append({
            "edges": row["edges"],
            "deltas": row["deltas"],
            "category": row["category"],
            "mst_cost_interaction": cost_residual,
            "secondary_interaction": secondary_residual,
        })

    cost_values = [r["mst_cost_interaction"] for r in records]
    secondary_values = [r["secondary_interaction"] for r in records]
    joint = Counter((r["mst_cost_interaction"], r["secondary_interaction"]) for r in records)
    return {
        "candidate_scenarios": result["candidate_scenarios"],
        "valid_scenarios": len(records),
        "excluded_scenarios": result["excluded_scenarios"],
        "baseline": {
            "mst_cost": baseline["mst_cost"],
            "secondary_minimum": baseline["secondary_minimum"],
        },
        "mst_cost_interaction": summarize(cost_values),
        "secondary_interaction": summarize(secondary_values),
        "joint_residual_counts": [
            {"mst_cost_interaction": x, "secondary_interaction": y, "count": joint[(x, y)]}
            for x, y in sorted(joint)
        ],
        "records": records,
        "scope": (
            "Baseline-centered second differences for primary MST cost and secondary "
            "minimum score, derived from the exact AH.7.428 paired/isolated profiles. "
            "These are discrete interaction diagnostics on this finite graph, not "
            "probabilities, derivatives, causal effects, or general theorems."
        ),
    }


if __name__ == "__main__":
    print(verify())
