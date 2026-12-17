#!/usr/bin/env python3
"""AH.7.464: exact MST transition events at every critical perturbation endpoint."""
import importlib.util
import json
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7456", HERE / "verify_stage583cz3ah7_456_all_edge_response_classes.py"
)
AH456 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH456)


def _key(record):
    return tuple(sorted(tuple(edge) for edge in record["tree"]))


def _family(records, edge, delta):
    scored = []
    for r in records:
        cost = Fraction(r["primary"]) + (delta if edge in r["tree"] else 0)
        scored.append((cost, r))
    minimum = min(x[0] for x in scored)
    winners = [r for cost, r in scored if cost == minimum]
    return minimum, sorted(_key(r) for r in winners), winners


def _serialize_family(family):
    return [[list(edge) for edge in tree] for tree in family]


def verify():
    vertices, weights, baseline, selected_base = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    base_cost = min(r["primary"] for r in records)
    base_msts = [r for r in records if r["primary"] == base_cost]
    base_family = {_key(r) for r in base_msts}
    events = []

    for edge in sorted(weights):
        in_base = {edge in r["tree"] for r in base_msts}
        if len(in_base) > 1:
            endpoints = [Fraction(0)]
            baseline_type = "mixed"
        else:
            baseline_type = "present" if in_base == {True} else "absent"
            bounds = []
            for r in records:
                if _key(r) in base_family:
                    continue
                gap = r["primary"] - base_cost
                diff = int(edge in r["tree"]) - int(in_base == {True})
                if diff == 1:
                    bounds.append(-Fraction(gap))
                elif diff == -1:
                    bounds.append(Fraction(gap))
            lower = max((x for x in bounds if x < 0), default=None)
            upper = min((x for x in bounds if x > 0), default=None)
            endpoints = sorted(set(x for x in (lower, upper) if x is not None))

        for endpoint in endpoints:
            left_delta = endpoint - Fraction(1, 2)
            right_delta = endpoint + Fraction(1, 2)
            at_cost, at_family, at_records = _family(records, edge, endpoint)
            left_cost, left_family, left_records = _family(records, edge, left_delta)
            right_cost, right_family, right_records = _family(records, edge, right_delta)
            tied_new = sorted(set(at_family) - set(left_family) - set(right_family))
            if not (set(left_family) <= set(at_family) and set(right_family) <= set(at_family)):
                raise AssertionError(f"endpoint family does not contain adjacent one-sided families: {edge}, {endpoint}")
            secondary_at = sorted(
                r["secondary"] + endpoint * r["coefficients"][edge]
                for r in at_records
            )
            events.append({
                "edge": list(edge),
                "baseline_membership": baseline_type,
                "critical_delta": str(endpoint),
                "weight_at_event": str(Fraction(weights[edge]) + endpoint),
                "at_event_primary_cost": str(at_cost),
                "at_event_mst_count": len(at_family),
                "at_event_mst_family": _serialize_family(at_family),
                "left_sample_delta": str(left_delta),
                "left_mst_count": len(left_family),
                "left_mst_family": _serialize_family(left_family),
                "right_sample_delta": str(right_delta),
                "right_mst_count": len(right_family),
                "right_mst_family": _serialize_family(right_family),
                "new_tied_tree_count": len(tied_new),
                "secondary_scores_at_event": [str(x) for x in secondary_at],
                "event_is_weight_zero_boundary": Fraction(weights[edge]) + endpoint == 0,
            })

    return {
        "vertices": len(vertices),
        "edge_count": len(weights),
        "baseline_mst_cost": base_cost,
        "baseline_mst_count": len(base_msts),
        "critical_event_count": len(events),
        "events": events,
        "method": "All spanning trees are enumerated. At each exact critical endpoint, the complete minimizing family is compared with the two adjacent open cells using rational samples ±1/2; all transition breakpoints are integral for this integer-weight instance.",
        "interpretation_limit": "These are phase transitions in the minimum-spanning-tree hierarchy of the auxiliary weighted graph, not topological changes or knot/link invariants.",
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
