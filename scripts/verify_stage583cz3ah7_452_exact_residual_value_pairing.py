#!/usr/bin/env python3
"""AH.7.452: compare exact joint residual-value multisets across AH.450 matches."""
import importlib.util
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent

def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

AH429 = load("ah7452_ah7429", "verify_stage583cz3ah7_429_interaction_residuals.py")
AH450 = load("ah7452_ah7450", "verify_stage583cz3ah7_450_common_companion_pairing.py")


def edge(value):
    return tuple(sorted(map(int, value)))


def pair_key(edges):
    return tuple(sorted(edge(e) for e in edges))


def compare_profiles(pairing, residual_records):
    """Pure comparison function; each pair is represented by a multiset of joint residuals."""
    by_pair = defaultdict(list)
    for row in residual_records:
        by_pair[pair_key(row["edges"])].append(
            (int(row["mst_cost_interaction"]), int(row["secondary_interaction"]))
        )

    comparisons = []
    equal_count = 0
    for match in pairing["reciprocal_transition_pairing"]:
        left_key = pair_key(match["edge_01_pair"])
        right_key = pair_key(match["edge_23_pair"])
        left = sorted(by_pair[left_key])
        right = sorted(by_pair[right_key])
        equal = Counter(left) == Counter(right)
        equal_count += int(equal)
        comparisons.append({
            "common_companion_edge": match["common_companion_edge"],
            "edge_01_pair": match["edge_01_pair"],
            "edge_23_pair": match["edge_23_pair"],
            "scenario_count_each": match["scenario_count_each"],
            "exact_joint_value_multiset_equal": equal,
            "edge_01_joint_values": [list(x) for x in left],
            "edge_23_joint_values": [list(x) for x in right],
        })

    if len(comparisons) != 16 or pairing["matched_pair_count"] != 16:
        raise AssertionError("exact value comparison must cover all 16 AH.450 matches")
    if any(len(row["edge_01_joint_values"]) != row["scenario_count_each"] for row in comparisons):
        raise AssertionError("edge_01 residual scenario exposure mismatch")
    if any(len(row["edge_23_joint_values"]) != row["scenario_count_each"] for row in comparisons):
        raise AssertionError("edge_23 residual scenario exposure mismatch")
    return {
        "pair_count": pairing["pair_count"],
        "scenario_count": pairing["scenario_count"],
        "matched_pair_count": len(comparisons),
        "exact_joint_value_multiset_equal_match_count": equal_count,
        "exact_joint_value_multiset_unequal_match_count": len(comparisons) - equal_count,
        "comparisons": comparisons,
        "scope": "Exact multiset comparison of the joint AH.429 integer residual values across the fixed AH.450 companion-edge bijection; finite descriptive result, not a universal invariance theorem."
    }


def verify():
    pairing = AH450.verify()
    residuals = AH429.verify()
    if residuals["valid_scenarios"] != pairing["scenario_count"]:
        raise AssertionError("AH.429/AH.450 scenario totals disagree")
    result = compare_profiles(pairing, residuals["records"])
    if result["pair_count"] != 153 or result["scenario_count"] != 578:
        raise AssertionError("global pair/scenario conservation failed")
    return result


if __name__ == "__main__":
    print(verify())
