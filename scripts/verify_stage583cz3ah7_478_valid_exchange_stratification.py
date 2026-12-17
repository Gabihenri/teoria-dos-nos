#!/usr/bin/env python3
"""AH.7.478: corrected role and endpoint-incidence stratification of valid tree exchanges."""
import importlib.util
import json
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7472", HERE / "verify_stage583cz3ah7_472_all_exchange_cut_updates.py"
)
AH472 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH472)
AH466 = AH472.AH466
AH456 = AH466.AH456


def _between_count(edges, left, right):
    return sum(1 for a, b in edges
               if (a in left and b in right) or (b in left and a in right))


def _bucket():
    return {"count": 0, "negative": 0, "zero": 0, "positive": 0,
            "sum": 0, "histogram": Counter()}


def _add(bucket, delta):
    bucket["count"] += 1
    bucket["negative"] += delta < 0
    bucket["zero"] += delta == 0
    bucket["positive"] += delta > 0
    bucket["sum"] += delta
    bucket["histogram"][str(delta)] += 1


def _serial(bucket):
    return {
        "count": bucket["count"],
        "negative": bucket["negative"],
        "zero": bucket["zero"],
        "positive": bucket["positive"],
        "signed_sum": bucket["sum"],
        "histogram": {k: bucket["histogram"][k]
                      for k in sorted(bucket["histogram"], key=int)},
    }


def verify():
    vertices, weights, baseline, _ = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    edge_set = set(weights)
    by_retained, by_removed, by_inserted = defaultdict(_bucket), defaultdict(_bucket), defaultdict(_bucket)
    by_incidence, by_triple = defaultdict(_bucket), defaultdict(_bucket)
    total = 0
    max_abs_delta = 0

    for record in records:
        tree = {tuple(edge) for edge in record["tree"]}
        for retained in sorted(tree):
            for removed in sorted(tree - {retained}):
                parts = AH472._components(vertices, tree, {retained, removed})
                removed_ends = set(removed)
                fragments = [part for part in parts if part & removed_ends]
                opposite = [part for part in parts if part not in fragments]
                if len(parts) != 3 or len(fragments) != 2 or len(opposite) != 1:
                    raise AssertionError("Expected U, W, B components")
                b_side = opposite[0]
                old_side = set().union(*fragments)
                old_slope = AH472._slope(edge_set, tree, old_side)
                f_cut = AH472._components(vertices, tree, {removed})

                for w_side, u_side in ((fragments[0], fragments[1]),
                                       (fragments[1], fragments[0])):
                    # Select only the orientation in which retained e connects U to B.
                    if not ((retained[0] in u_side and retained[1] in b_side)
                            or (retained[1] in u_side and retained[0] in b_side)):
                        continue
                    for inserted in sorted(edge_set - tree):
                        if not ((inserted[0] in w_side and inserted[1] in b_side)
                                or (inserted[1] in w_side and inserted[0] in b_side)):
                            continue
                        if not ((inserted[0] in f_cut[0]) != (inserted[1] in f_cut[0])):
                            # The cut criterion is the exact tree-exchange validity test.
                            if not ((inserted[0] in f_cut[1]) != (inserted[1] in f_cut[1])):
                                raise AssertionError("Inserted edge does not cross the cut of T-f")
                        new_tree = tree - {removed} | {inserted}
                        new_slope = AH472._slope(edge_set, new_tree, set(u_side))
                        raw_wb = _between_count(edge_set, w_side, b_side)
                        raw_uw = _between_count(edge_set, u_side, w_side)
                        delta = raw_wb - raw_uw
                        observed = old_slope - new_slope
                        if delta != observed:
                            raise AssertionError(
                                f"Raw boundary identity mismatch {retained},{removed},{inserted}: "
                                f"{delta} != {observed}"
                            )

                        e_set, f_set, g_set = map(set, (retained, removed, inserted))
                        signature = (
                            len(e_set & f_set), len(e_set & g_set),
                            len(f_set & g_set), len(e_set | f_set | g_set)
                        )
                        _add(by_retained[retained], delta)
                        _add(by_removed[removed], delta)
                        _add(by_inserted[inserted], delta)
                        _add(by_incidence[signature], delta)
                        _add(by_triple[(retained, removed, inserted)], delta)
                        total += 1
                        max_abs_delta = max(max_abs_delta, abs(delta))

    def edge_rows(data):
        return [{"edge": list(edge), **_serial(bucket)}
                for edge, bucket in sorted(data.items())]

    incidence_rows = [
        {"signature_ef_eg_fg_union": list(key), **_serial(bucket)}
        for key, bucket in sorted(by_incidence.items())
    ]
    triple_rows = [
        {"retained": list(key[0]), "removed": list(key[1]),
         "inserted": list(key[2]), **_serial(bucket)}
        for key, bucket in sorted(by_triple.items())
    ]
    return {
        "vertices": len(vertices),
        "edges": len(weights),
        "spanning_trees": len(records),
        "valid_tree_exchange_witnesses": total,
        "distinct_valid_ordered_triples": len(triple_rows),
        "retained_edge_profiles": edge_rows(by_retained),
        "removed_edge_profiles": edge_rows(by_removed),
        "inserted_edge_profiles": edge_rows(by_inserted),
        "endpoint_incidence_pattern_count": len(incidence_rows),
        "endpoint_incidence_profiles": incidence_rows,
        "global_delta_histogram": {
            str(k): v for k, v in sorted(
                Counter({int(k): n for b in by_triple.values()
                         for k, n in b["histogram"].items()}).items()
            )
        },
        "maximum_absolute_delta": max_abs_delta,
        "baseline_mst_cost": baseline["mst_cost"],
        "baseline_mst_count": baseline["mst_count"],
        "all_profiles_restrict_to_valid_tree_exchanges": total == 828696,
        "all_valid_exchange_deltas_match_raw_boundary_identity": True,
        "interpretation_limit": "Corrected descriptive census of connected one-edge spanning-tree exchanges in the auxiliary graph; not a probabilistic law or a knot/link invariant."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
