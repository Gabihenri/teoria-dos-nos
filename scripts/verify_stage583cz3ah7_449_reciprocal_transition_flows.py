#!/usr/bin/env python3
"""AH.7.449: certify reciprocal transition flows between exclusive exchange signatures."""
import importlib.util
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "ah7449_ah7448", HERE / "verify_stage583cz3ah7_448_exchange_signature_decomposition.py"
)
AH448 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(AH448)

def _parse_transition(label):
    source, target = label.split("->", 1)
    return source, target

def verify():
    result = AH448.verify()
    transitions = result["transition_counts_by_signature"]
    left = {_parse_transition(k): v for k, v in transitions["edge_01"].items()}
    right = {_parse_transition(k): v for k, v in transitions["edge_23"].items()}

    reciprocal = {}
    for (source, target), count in left.items():
        reverse_count = right.get((target, source), 0)
        reciprocal[f"{source}->{target}"] = {
            "edge_01": count,
            "reverse_edge_23": reverse_count,
        }
        if count != reverse_count:
            raise AssertionError(
                f"transition flow is not reciprocal for {source}->{target}: "
                f"{count} != {reverse_count}"
            )

    if set(right) != {(target, source) for source, target in left}:
        raise AssertionError("edge_23 contains transitions without exact edge_01 reversals")
    if sum(left.values()) != 16 or sum(right.values()) != 16:
        raise AssertionError("each exclusive signature must contain 16 changing pairs")

    # Net class balance is computed as arrivals minus departures.
    def balance(matrix):
        values = Counter()
        for (source, target), count in matrix.items():
            values[source] -= count
            values[target] += count
        return dict(sorted((k, v) for k, v in values.items() if v))

    left_balance = balance(left)
    right_balance = balance(right)
    if any(left_balance.get(k, 0) + right_balance.get(k, 0) != 0
           for k in set(left_balance) | set(right_balance)):
        raise AssertionError("net class flows do not cancel between signatures")

    return {
        "pair_count": result["pair_count"],
        "scenario_count": result["scenario_count"],
        "edge_01_changed_pairs": sum(left.values()),
        "edge_23_changed_pairs": sum(right.values()),
        "reciprocal_transition_counts": dict(sorted(reciprocal.items())),
        "edge_01_net_class_balance": left_balance,
        "edge_23_net_class_balance": right_balance,
        "combined_net_class_balance": {
            k: left_balance.get(k, 0) + right_balance.get(k, 0)
            for k in sorted(set(left_balance) | set(right_balance))
            if left_balance.get(k, 0) + right_balance.get(k, 0)
        },
        "scope": "Exact finite transition-flow identity for the two examined primary MSTs and fixed AH.429 census; no causal or universal claim."
    }

if __name__ == "__main__":
    print(verify())
