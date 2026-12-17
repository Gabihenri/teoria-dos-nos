#!/usr/bin/env python3
"""AH.7.466: exact secondary lower envelopes on both sides of each MST switch."""
import importlib.util
import json
from fractions import Fraction
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7456", HERE / "verify_stage583cz3ah7_456_all_edge_response_classes.py"
)
AH456 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH456)


def _key(record):
    return tuple(sorted(tuple(edge) for edge in record["tree"]))


def _serialize(records):
    return [[list(edge) for edge in _key(r)] for r in sorted(records, key=_key)]


def _line(record, edge):
    # Secondary functional under a single-edge weight perturbation.
    return Fraction(record["secondary"]), Fraction(record["coefficients"][edge])


def _value(line, delta):
    intercept, slope = line
    return intercept + slope * delta


def _active(records, edge, delta):
    scored = [(_value(_line(r, edge), delta), r) for r in records]
    best = min(value for value, _ in scored)
    return [r for value, r in scored if value == best]


def _sample_between(left, right):
    if left is None and right is None:
        return Fraction(0)
    if left is None:
        return right - 1
    if right is None:
        return left + 1
    return (left + right) / 2


def _lower_envelope(records, edge, lower, upper):
    """Return exact active breakpoints and open-cell minimizers on (lower, upper)."""
    lines = {_line(r, edge) for r in records}
    crossings = set()
    for (b1, m1), (b2, m2) in combinations(sorted(lines), 2):
        if m1 != m2:
            x = (b2 - b1) / (m1 - m2)
            if (lower is None or x > lower) and (upper is None or x < upper):
                crossings.add(x)
    candidates = sorted(crossings)
    active_events = []
    active_cells = []
    bounds = [lower] + candidates + [upper]
    for left, right in zip(bounds, bounds[1:]):
        sample = _sample_between(left, right)
        winners = _active(records, edge, sample)
        active_cells.append({
            "interval": {
                "lower": str(left) if left is not None else None,
                "upper": str(right) if right is not None else None,
                "both_open": True,
            },
            "sample": str(sample),
            "minimum": str(_value(_line(winners[0], edge), sample)),
            "minimizer_count": len(winners),
            "minimizers": _serialize(winners),
            "active_lines": sorted(
                [[str(b), str(m)] for b, m in {_line(r, edge) for r in winners}],
                key=lambda x: (Fraction(x[0]), Fraction(x[1])),
            ),
        })
    for i, x in enumerate(candidates):
        left_winners = _active(records, edge, _sample_between(bounds[i], x))
        right_winners = _active(records, edge, _sample_between(x, bounds[i + 2]))
        at_winners = _active(records, edge, x)
        left_lines = {_line(r, edge) for r in left_winners}
        right_lines = {_line(r, edge) for r in right_winners}
        at_lines = {_line(r, edge) for r in at_winners}
        if left_lines != right_lines and (left_lines | right_lines) <= at_lines:
            active_events.append({
                "delta": str(x),
                "secondary_minimum": str(_value(_line(at_winners[0], edge), x)),
                "left_minimizer_count": len(left_winners),
                "at_minimizer_count": len(at_winners),
                "right_minimizer_count": len(right_winners),
                "left_minimizers": _serialize(left_winners),
                "at_minimizers": _serialize(at_winners),
                "right_minimizers": _serialize(right_winners),
                "left_active_lines": sorted([[str(b), str(m)] for b, m in left_lines]),
                "right_active_lines": sorted([[str(b), str(m)] for b, m in right_lines]),
            })
    return active_events, active_cells


def verify():
    vertices, weights, baseline, selected_base = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    edge_results = []
    total_secondary_switches = 0

    for edge in sorted(weights):
        with_edge = [r for r in records if edge in r["tree"]]
        without_edge = [r for r in records if edge not in r["tree"]]
        min_with = min(Fraction(r["primary"]) for r in with_edge)
        min_without = min(Fraction(r["primary"]) for r in without_edge)
        with_winners = [r for r in with_edge if Fraction(r["primary"]) == min_with]
        without_winners = [r for r in without_edge if Fraction(r["primary"]) == min_without]
        critical = min_without - min_with
        # Primary MSTs contain e to the left of the switch, and exclude e to the right.
        left_lower = -Fraction(weights[edge])
        left_upper = critical
        right_lower = max(left_lower, critical)
        left_events, left_cells = _lower_envelope(with_winners, edge, left_lower, left_upper)
        right_events, right_cells = _lower_envelope(without_winners, edge, right_lower, None)
        total_secondary_switches += len(left_events) + len(right_events)

        at_primary = with_winners + without_winners
        critical_scores = sorted(
            Fraction(r["secondary"]) + critical * Fraction(r["coefficients"][edge])
            for r in at_primary
        )
        critical_min = min(critical_scores)
        critical_secondary_winners = [
            r for r in at_primary
            if Fraction(r["secondary"]) + critical * Fraction(r["coefficients"][edge]) == critical_min
        ]
        edge_results.append({
            "edge": list(edge),
            "baseline_weight": weights[edge],
            "primary_switch_delta": str(critical),
            "positive_weight_domain": f"delta > {-weights[edge]}",
            "left_primary_family": "trees containing the perturbed edge",
            "left_secondary_envelope_domain": {
                "lower": str(left_lower), "upper": str(left_upper),
                "lower_open": True, "upper_open": True,
            },
            "left_secondary_switches": left_events,
            "left_secondary_open_cells": left_cells,
            "right_primary_family": "trees excluding the perturbed edge",
            "right_secondary_envelope_domain": {
                "lower": str(right_lower), "upper": None,
                "lower_open": True, "upper_open": False,
            },
            "right_secondary_switches": right_events,
            "right_secondary_open_cells": right_cells,
            "secondary_minimum_at_primary_switch": str(critical_min),
            "secondary_minimizers_at_primary_switch": _serialize(critical_secondary_winners),
            "secondary_minimizer_count_at_primary_switch": len(critical_secondary_winners),
            "secondary_switch_count": len(left_events) + len(right_events),
        })

    return {
        "vertices": len(vertices),
        "edge_count": len(weights),
        "baseline_mst_cost": baseline["mst_cost"],
        "baseline_mst_count": baseline["mst_count"],
        "baseline_secondary_minimum": baseline["secondary_minimum"],
        "edge_results": edge_results,
        "total_secondary_switches": total_secondary_switches,
        "edges_with_secondary_switches": [
            row["edge"] for row in edge_results if row["secondary_switch_count"] > 0
        ],
        "method": "All spanning trees are enumerated. On either side of each exact primary switch, the primary-minimizing family is fixed. Each tree contributes an exact affine secondary score b+m*delta; all pairwise rational intersections are enumerated and only lower-envelope changes are retained. The positive-weight constraint delta > -w(e) is imposed.",
        "interpretation_limit": "Secondary switches are changes in the lexicographic tie-break among MSTs of the auxiliary weighted graph. They are not topological changes or knot/link invariants.",
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
