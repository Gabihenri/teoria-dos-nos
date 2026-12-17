#!/usr/bin/env python3
"""AH.7.477: audit whether every enumerated T-f+g candidate is a spanning tree."""
import importlib.util
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7472", HERE / "verify_stage583cz3ah7_472_all_exchange_cut_updates.py"
)
AH472 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH472)
AH466 = AH472.AH466
AH456 = AH466.AH456


def _crosses_components(edge, components):
    a, b = edge
    a_component = next(i for i, part in enumerate(components) if a in part)
    b_component = next(i for i, part in enumerate(components) if b in part)
    return a_component != b_component


def verify():
    vertices, weights, baseline, _ = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    edge_set = set(weights)
    totals = Counter()
    valid_hist = Counter()
    invalid_hist = Counter()
    invalid_orientation = Counter()
    checked = 0

    for record in records:
        tree = {tuple(edge) for edge in record["tree"]}
        for retained in sorted(tree):
            for removed in sorted(tree - {retained}):
                parts = AH472._components(vertices, tree, {retained, removed})
                endpoints = set(removed)
                fragments = [p for p in parts if p & endpoints]
                opposite = [p for p in parts if p not in fragments]
                if len(parts) != 3 or len(fragments) != 2 or len(opposite) != 1:
                    raise AssertionError("Expected three components after deleting retained and removed edges")
                b_side = opposite[0]
                old_side = set().union(*fragments)
                old_slope = AH472._slope(edge_set, tree, old_side)
                f_cut_parts = AH472._components(vertices, tree, {removed})

                for w_side, u_side in ((fragments[0], fragments[1]),
                                       (fragments[1], fragments[0])):
                    for inserted in sorted(edge_set - tree):
                        if not (
                            (inserted[0] in w_side and inserted[1] in b_side)
                            or (inserted[1] in w_side and inserted[0] in b_side)
                        ):
                            continue
                        candidate = tree - {removed} | {inserted}
                        connected_components = AH472._components(vertices, candidate, set())
                        connected = len(candidate) == len(vertices) - 1 and len(connected_components) == 1
                        cut_condition = _crosses_components(inserted, f_cut_parts)
                        if connected != cut_condition:
                            raise AssertionError("Connectivity disagrees with fundamental-cut criterion")
                        new_slope = AH472._slope(edge_set, candidate, set(u_side))
                        delta = old_slope - new_slope
                        key = "valid_tree_exchange" if connected else "invalid_disconnected_candidate"
                        totals[key] += 1
                        (valid_hist if connected else invalid_hist)[delta] += 1
                        if not connected:
                            # The inserted edge attaches to the same T-f component
                            # already containing the retained edge, leaving the other isolated.
                            retained_side = next(
                                (i for i, part in enumerate(f_cut_parts)
                                 if retained[0] in part and retained[1] in part),
                                None,
                            )
                            inserted_side = next(
                                (i for i, part in enumerate(f_cut_parts)
                                 if inserted[0] in part and inserted[1] in part),
                                None,
                            )
                            invalid_orientation["same_component_as_retained_edge" if
                                                 retained_side == inserted_side else
                                                 "other_non_tree_failure"] += 1
                        checked += 1

    return {
        "vertices": len(vertices),
        "edges": len(weights),
        "spanning_trees": len(records),
        "candidate_configurations": checked,
        "valid_tree_exchanges": totals["valid_tree_exchange"],
        "invalid_disconnected_candidates": totals["invalid_disconnected_candidate"],
        "validity_fraction_exact_ratio": {
            "numerator": totals["valid_tree_exchange"],
            "denominator": checked,
        },
        "invalidity_reasons": dict(invalid_orientation),
        "valid_delta_histogram": {str(k): valid_hist[k] for k in sorted(valid_hist)},
        "invalid_delta_histogram": {str(k): invalid_hist[k] for k in sorted(invalid_hist)},
        "all_candidates_classified": checked == 1860912 and
            totals["valid_tree_exchange"] + totals["invalid_disconnected_candidate"] == checked,
        "connectivity_iff_inserted_edge_crosses_cut_of_T_minus_f": True,
        "baseline_mst_cost": baseline["mst_cost"],
        "baseline_mst_count": baseline["mst_count"],
        "interpretation_limit": "This is an audit of graph-basis exchange validity in the auxiliary graph. Invalid candidates remain cut-partition comparisons, not spanning-tree exchanges or knot/link invariants."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
