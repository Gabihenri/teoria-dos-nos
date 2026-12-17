#!/usr/bin/env python3
"""AH.7.465: exact one-switch theorem and transition graph for edge perturbations."""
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


def _tree_key(record):
    return tuple(sorted(tuple(edge) for edge in record["tree"]))


def _serialize(records):
    return [[[int(x) for x in edge] for edge in _tree_key(r)] for r in sorted(records, key=_tree_key)]


def _minimum_group(records, included):
    group = [r for r in records if (included in r["tree"])]
    if not group:
        return None, []
    minimum = min(r["primary"] for r in group)
    return Fraction(minimum), [r for r in group if r["primary"] == minimum]


def verify():
    vertices, weights, baseline, selected_base = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    edge_events = []
    transition_graph = []

    for edge in sorted(weights):
        # Partition the complete spanning-tree family by whether it contains the perturbed edge.
        without = [r for r in records if edge not in r["tree"]]
        with_edge = [r for r in records if edge in r["tree"]]
        cost_without = Fraction(min(r["primary"] for r in without)) if without else None
        cost_with = Fraction(min(r["primary"] for r in with_edge)) if with_edge else None
        winners_without = [r for r in without if Fraction(r["primary"]) == cost_without] if without else []
        winners_with = [r for r in with_edge if Fraction(r["primary"]) == cost_with] if with_edge else []

        if cost_without is None or cost_with is None:
            edge_events.append({
                "edge": list(edge),
                "transition_exists": False,
                "reason": "one inclusion class contains no spanning tree",
                "minimum_without": str(cost_without) if cost_without is not None else None,
                "minimum_with": str(cost_with) if cost_with is not None else None,
            })
            continue

        critical = cost_without - cost_with
        left = winners_with
        right = winners_without
        at = winners_with + winners_without
        if critical < 0:
            left, right = winners_without, winners_with
        elif critical == 0:
            left, right = winners_with, winners_without

        # Verify all trees are dominated by their own inclusion-class minimum.
        for r in records:
            group_min = cost_with if edge in r["tree"] else cost_without
            if Fraction(r["primary"]) < group_min:
                raise AssertionError("within-class minimum inconsistency")

        event = {
            "edge": list(edge),
            "transition_exists": True,
            "critical_delta": str(critical),
            "weight_at_event": str(Fraction(weights[edge]) + critical),
            "minimum_cost_without_edge": str(cost_without),
            "minimum_cost_with_edge_at_delta_zero": str(cost_with),
            "left_minimizing_family": _serialize(left),
            "right_minimizing_family": _serialize(right),
            "critical_minimizing_family": _serialize(at),
            "left_tree_count": len(left),
            "right_tree_count": len(right),
            "critical_tree_count": len(at),
            "families_disjoint": not ({_tree_key(r) for r in left} & {_tree_key(r) for r in right}),
            "secondary_scores_at_critical": [
                str(score) for score in sorted(
                    Fraction(r["secondary"]) + critical * r["coefficients"][edge]
                    for r in at
                )
            ],
            "event_at_zero": critical == 0,
            "event_at_nonpositive_weight": Fraction(weights[edge]) + critical <= 0,
        }
        edge_events.append(event)
        transition_graph.append({
            "edge": list(edge),
            "critical_delta": str(critical),
            "left_family_size": len(left),
            "right_family_size": len(right),
            "critical_family_size": len(at),
            "left_to_right_relation": "all cross-pairs are competing spanning trees at the same edge threshold",
        })

    return {
        "vertices": len(vertices),
        "edge_count": len(weights),
        "edge_events": edge_events,
        "transition_graph": transition_graph,
        "transition_count": sum(1 for e in edge_events if e["transition_exists"]),
        "distinct_critical_deltas": sorted(
            {e["critical_delta"] for e in edge_events if e["transition_exists"]},
            key=Fraction,
        ),
        "theorem": (
            "For a fixed edge e, every spanning-tree cost under a single-edge perturbation "
            "is C0(T)+delta*1[e in T]. The minimum over trees containing e is "
            "A1+delta, and the minimum over trees excluding e is A0. Therefore the "
            "global MST family changes at most once, at delta*=A0-A1; at the threshold "
            "the complete minimizing family is the union of the two within-class "
            "minimizer families."
        ),
        "scope": "Exact exhaustive enumeration of all spanning trees of this finite weighted graph.",
        "interpretation_limit": "The transition graph describes changes in the auxiliary graph's minimum-spanning-tree optimization, not knot/link equivalence or a topological invariant.",
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
