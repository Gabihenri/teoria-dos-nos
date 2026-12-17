#!/usr/bin/env python3
"""AH.7.454: decompose the exceptional aligned secondary residual into raw terms."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent

def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

AH428 = load("ah7454_ah7428", "verify_stage583cz3ah7_428_pairwise_synergy.py")
AH429 = load("ah7454_ah7429", "verify_stage583cz3ah7_429_interaction_residuals.py")
EDGE_01, EDGE_23, COMPANION = (0, 1), (2, 3), (1, 3)

def edge(value):
    return tuple(sorted(map(int, value)))

def pair_key(edges):
    return tuple(sorted(edge(e) for e in edges))

def scenario_key(row, exchanged, companion):
    if len(row["edges"]) != len(row["deltas"]):
        raise AssertionError("edge/delta arity mismatch")
    values = {edge(e): int(d) for e, d in zip(row["edges"], row["deltas"])}
    if len(values) != len(row["edges"]):
        raise AssertionError("duplicate edge in scenario")
    if set(values) != {exchanged, companion}:
        raise AssertionError("unexpected edge pair")
    return values[exchanged], values[companion]

def decompose(row, baseline_secondary, exchanged, companion):
    pair = int(row["pair_secondary_minimum"])
    if len(row["edges"]) != 2 or len(row["deltas"]) != 2:
        raise AssertionError("raw pair scenario must contain two edges and two deltas")
    isolated_by_edge = {
        edge(row["edges"][0]): row["isolated_a"],
        edge(row["edges"][1]): row["isolated_b"],
    }
    if set(isolated_by_edge) != {exchanged, companion}:
        raise AssertionError("isolated profiles do not match the two scenario edges")
    isolated_a = int(isolated_by_edge[exchanged]["secondary_minimum"])
    isolated_b = int(isolated_by_edge[companion]["secondary_minimum"])
    baseline = int(baseline_secondary)
    residual = pair - isolated_a - isolated_b + baseline
    return {
        "pair_secondary_minimum": pair,
        "isolated_exchanged_edge_secondary_minimum": isolated_a,
        "isolated_companion_edge_secondary_minimum": isolated_b,
        "baseline_secondary_minimum": baseline,
        "signed_sum": [pair, -isolated_a, -isolated_b, baseline],
        "reconstructed_secondary_interaction": residual,
    }

def verify():
    pair_result = AH428.verify()
    baseline = int(pair_result["baseline"]["secondary_minimum"])
    raw = {}
    for row in pair_result["records"]:
        edges = pair_key(row["edges"])
        if edges not in {pair_key([EDGE_01, COMPANION]), pair_key([EDGE_23, COMPANION])}:
            continue
        exchanged = EDGE_01 if EDGE_01 in edges else EDGE_23
        key = scenario_key(row, exchanged, COMPANION)
        if key in raw.setdefault(edges, {}):
            raise AssertionError("duplicate raw signed scenario")
        raw[edges][key] = row
    residuals = {}
    for row in pair_result["records"]:
        edges = pair_key(row["edges"])
        if edges in raw:
            exchanged = EDGE_01 if EDGE_01 in edges else EDGE_23
            key = scenario_key(row, exchanged, COMPANION)
            residuals[(edges, key)] = AH429.interaction_residual(
                int(row["pair_secondary_minimum"]),
                int(row["isolated_a"]["secondary_minimum"]),
                int(row["isolated_b"]["secondary_minimum"]),
                baseline,
            )
    left_key, right_key = pair_key([EDGE_01, COMPANION]), pair_key([EDGE_23, COMPANION])
    if len(raw.get(left_key, {})) != 4 or len(raw.get(right_key, {})) != 4:
        raise AssertionError("exceptional pair must expose four scenarios on each side")
    if set(raw[left_key]) != set(raw[right_key]):
        raise AssertionError("signed scenarios do not align")
    scenarios = []
    for key in sorted(raw[left_key]):
        left, right = decompose(raw[left_key][key], baseline, EDGE_01, COMPANION), decompose(raw[right_key][key], baseline, EDGE_23, COMPANION)
        for side, values in ((left_key, left), (right_key, right)):
            if values["reconstructed_secondary_interaction"] != residuals[(side, key)]:
                raise AssertionError("raw decomposition disagrees with AH.429 residual")
        scenarios.append({
            "exchanged_edge_delta": key[0], "companion_edge_delta": key[1],
            "edge_01_terms": left, "edge_23_terms": right,
            "residuals_equal": left["reconstructed_secondary_interaction"] == right["reconstructed_secondary_interaction"],
        })
    different = [x for x in scenarios if not x["residuals_equal"]]
    if len(different) != 1:
        raise AssertionError("expected exactly one exceptional signed residual")
    exceptional = different[0]
    if (exceptional["exchanged_edge_delta"], exceptional["companion_edge_delta"]) != (-1, 1):
        raise AssertionError("unexpected signed location of exceptional residual")
    if exceptional["edge_01_terms"]["reconstructed_secondary_interaction"] != -6:
        raise AssertionError("unexpected edge_01 exceptional residual")
    if exceptional["edge_23_terms"]["reconstructed_secondary_interaction"] != 2:
        raise AssertionError("unexpected edge_23 exceptional residual")
    return {
        "companion_edge": list(COMPANION), "scenario_count_each_side": 4,
        "equal_residual_scenario_count": 3, "different_residual_scenario_count": 1,
        "scenarios": scenarios,
        "interpretation": "Exact arithmetic decomposition of the secondary interaction residual for one finite exceptional companion pair; descriptive only, not causal or universal.",
    }

if __name__ == "__main__":
    print(verify())
