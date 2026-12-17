#!/usr/bin/env python3
"""AH.7.453: align AH.452 residual pairs by the signed perturbations."""
import importlib.util
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH429 = load("ah7453_ah7429", "verify_stage583cz3ah7_429_interaction_residuals.py")
AH450 = load("ah7453_ah7450", "verify_stage583cz3ah7_450_common_companion_pairing.py")

EDGE_01 = (0, 1)
EDGE_23 = (2, 3)


def edge(value):
    return tuple(sorted(map(int, value)))


def pair_key(edges):
    return tuple(sorted(edge(e) for e in edges))


def aligned_scenario_key(record, exchanged_edge, companion):
    if len(record["edges"]) != len(record["deltas"]):
        raise AssertionError("edge/delta arity mismatch in residual record")
    deltas = {edge(e): int(d) for e, d in zip(record["edges"], record["deltas"])}
    if len(deltas) != len(record["edges"]):
        raise AssertionError("duplicate edge in residual record")
    if set(deltas) != {exchanged_edge, companion}:
        raise AssertionError("scenario edges do not match the companion pairing")
    return deltas[exchanged_edge], deltas[companion]


def compare_aligned_scenarios(pairing, residual_records):
    by_pair = defaultdict(list)
    for row in residual_records:
        by_pair[pair_key(row["edges"])].append(row)

    comparisons = []
    for match in pairing["reciprocal_transition_pairing"]:
        companion = edge(match["common_companion_edge"])
        left_edges = match["edge_01_pair"]
        right_edges = match["edge_23_pair"]
        left_key, right_key = pair_key(left_edges), pair_key(right_edges)
        left_rows, right_rows = {}, {}
        for row in by_pair[left_key]:
            key = aligned_scenario_key(row, EDGE_01, companion)
            if key in left_rows:
                raise AssertionError("duplicate left perturbation scenario")
            left_rows[key] = row
        for row in by_pair[right_key]:
            key = aligned_scenario_key(row, EDGE_23, companion)
            if key in right_rows:
                raise AssertionError("duplicate right perturbation scenario")
            right_rows[key] = row
        if set(left_rows) != set(right_rows):
            raise AssertionError("left/right signed perturbation scenarios do not align")

        scenarios = []
        for key in sorted(left_rows):
            a, b = left_rows[key], right_rows[key]
            av = (int(a["mst_cost_interaction"]), int(a["secondary_interaction"]))
            bv = (int(b["mst_cost_interaction"]), int(b["secondary_interaction"]))
            scenarios.append({
                "exchanged_edge_delta": key[0],
                "companion_edge_delta": key[1],
                "edge_01_residual": list(av),
                "edge_23_residual": list(bv),
                "equal": av == bv,
            })
        comparisons.append({
            "common_companion_edge": list(companion),
            "edge_01_pair": left_edges,
            "edge_23_pair": right_edges,
            "scenario_count": len(scenarios),
            "aligned_scenario_count": len(scenarios),
            "equal_scenario_count": sum(x["equal"] for x in scenarios),
            "different_scenario_count": sum(not x["equal"] for x in scenarios),
            "scenarios": scenarios,
        })

    if any(x["scenario_count"] != x["aligned_scenario_count"] for x in comparisons):
        raise AssertionError("scenario alignment incomplete")
    return {
        "pair_count": pairing["pair_count"],
        "scenario_count": pairing["scenario_count"],
        "matched_pair_count": len(comparisons),
        "scenario_equal_count": sum(x["equal_scenario_count"] for x in comparisons),
        "scenario_different_count": sum(x["different_scenario_count"] for x in comparisons),
        "comparisons": comparisons,
        "scope": "Finite alignment by signed perturbation deltas for the fixed AH.429 records and AH.450 companion bijection; descriptive only."
    }


def verify():
    pairing = AH450.verify()
    residuals = AH429.verify()
    if residuals["valid_scenarios"] != pairing["scenario_count"]:
        raise AssertionError("AH.429/AH.450 scenario totals disagree")
    result = compare_aligned_scenarios(pairing, residuals["records"])
    if result["matched_pair_count"] != 16:
        raise AssertionError("expected all 16 AH.450 matches")
    if result["pair_count"] != 153 or result["scenario_count"] != 578:
        raise AssertionError("global pair/scenario conservation failed")
    exception = [x for x in result["comparisons"] if x["common_companion_edge"] == [1, 3]]
    if len(exception) != 1:
        raise AssertionError("expected exactly one (1,3) companion exception")
    return result


if __name__ == "__main__":
    print(verify())
