#!/usr/bin/env python3
"""AH.7.472: exhaustive audit of fundamental-cut updates under single-edge tree exchanges."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7466", HERE / "verify_stage583cz3ah7_466_secondary_lower_envelopes.py"
)
AH466 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH466)
AH456 = AH466.AH456


def _components(vertices, tree, removed):
    adjacency = {v: [] for v in vertices}
    for edge in tree:
        if edge in removed:
            continue
        a, b = edge
        adjacency[a].append(b)
        adjacency[b].append(a)
    seen, parts = set(), []
    for start in vertices:
        if start in seen:
            continue
        stack, part = [start], set()
        seen.add(start)
        while stack:
            v = stack.pop()
            part.add(v)
            for u in adjacency[v]:
                if u not in seen:
                    seen.add(u)
                    stack.append(u)
        parts.append(part)
    return parts


def _crosses(edge, side):
    return (edge[0] in side) != (edge[1] in side)


def _slope(weights, tree, side):
    return sum(
        1 for edge in weights
        if edge not in tree and _crosses(edge, side)
    )


def verify():
    vertices, weights, baseline, _ = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    edge_set = set(weights)
    checked = 0
    by_removed_edge = {}
    slope_drop_histogram = {}
    max_abs_drop = 0
    for record in records:
        tree = {tuple(edge) for edge in record["tree"]}
        for e in sorted(tree):
            for f in sorted(tree - {e}):
                parts = _components(vertices, tree, {e, f})
                if len(parts) != 3:
                    raise AssertionError("Removing two distinct tree edges must yield three components")
                f_endpoints = set(f)
                f_parts = [part for part in parts if part & f_endpoints]
                if len(f_parts) != 2 or any(len(part & f_endpoints) != 1 for part in f_parts):
                    raise AssertionError("The removed edge endpoints must lie in two distinct components")
                b_parts = [part for part in parts if part not in f_parts]
                if len(b_parts) != 1:
                    raise AssertionError("Exactly one component must be opposite the removed-edge split")
                b_side = b_parts[0]
                old_side = set().union(*f_parts)
                old_slope = _slope(edge_set, tree, old_side)
                for w_side, u_side in ((f_parts[0], f_parts[1]), (f_parts[1], f_parts[0])):
                    for g in sorted(edge_set - tree):
                        if not ((g[0] in w_side and g[1] in b_side) or
                                (g[1] in w_side and g[0] in b_side)):
                            continue
                        new_tree = tree - {f} | {g}
                        new_side = set(u_side)
                        new_slope = _slope(edge_set, new_tree, new_side)
                        # Common chord pool after separating the exchanged pair:
                        # g is the old chord crossing A|B; f is the new chord crossing U|(W+B).
                        common_pool = edge_set - tree - {g}
                        common_old = sum(1 for h in common_pool if _crosses(h, old_side))
                        common_new = sum(1 for h in common_pool if _crosses(h, new_side))
                        predicted_drop = common_old - common_new
                        observed_drop = old_slope - new_slope
                        if predicted_drop != observed_drop:
                            raise AssertionError(
                                f"cut-update mismatch T={sorted(tree)} e={e} f={f} g={g}: "
                                f"observed={observed_drop}, predicted={predicted_drop}"
                            )
                        checked += 1
                        by_removed_edge[str(f)] = by_removed_edge.get(str(f), 0) + 1
                        slope_drop_histogram[str(observed_drop)] = slope_drop_histogram.get(str(observed_drop), 0) + 1
                        max_abs_drop = max(max_abs_drop, abs(observed_drop))
    return {
        "vertices": len(vertices),
        "edges": len(weights),
        "spanning_trees": len(records),
        "valid_ordered_exchange_witnesses": checked,
        "distinct_removed_edges_seen": len(by_removed_edge),
        "slope_drop_histogram": slope_drop_histogram,
        "maximum_absolute_slope_change": max_abs_drop,
        "all_cut_update_identities_verified": True,
        "baseline_mst_cost": baseline["mst_cost"],
        "baseline_mst_count": baseline["mst_count"],
        "method": "Enumerate every spanning tree, ordered pair (e,f) of distinct tree edges, both components of T-e-f as candidate W, and every non-tree edge g joining W to the third component B. Compare the exact sensitivity slopes before and after T-f+g with the common-chord cut-boundary difference.",
        "interpretation_limit": "This is an exhaustive combinatorial audit of one-edge spanning-tree exchanges in the auxiliary graph; it is not a knot or link invariant.",
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
