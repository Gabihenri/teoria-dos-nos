#!/usr/bin/env python3
"""AH.7.473: stratify exact cut-slope changes by retained, removed and inserted edges."""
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


def _new_bucket():
    return {"count": 0, "negative": 0, "zero": 0, "positive": 0,
            "sum": 0, "min": None, "max": None, "histogram": Counter()}


def _add(bucket, value):
    bucket["count"] += 1
    bucket["sum"] += value
    bucket["negative"] += value < 0
    bucket["zero"] += value == 0
    bucket["positive"] += value > 0
    bucket["min"] = value if bucket["min"] is None else min(bucket["min"], value)
    bucket["max"] = value if bucket["max"] is None else max(bucket["max"], value)
    bucket["histogram"][str(value)] += 1


def _serial(bucket):
    return {**{k: bucket[k] for k in
               ("count", "negative", "zero", "positive", "sum", "min", "max")},
            "histogram": dict(sorted(bucket["histogram"].items(), key=lambda x: int(x[0])))}


def verify():
    vertices, weights, baseline, _ = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    edge_set = set(weights)
    by_retained = defaultdict(_new_bucket)
    by_removed = defaultdict(_new_bucket)
    by_inserted = defaultdict(_new_bucket)
    by_triple = defaultdict(_new_bucket)
    total = 0

    for record in records:
        tree = {tuple(edge) for edge in record["tree"]}
        for retained in sorted(tree):
            for removed in sorted(tree - {retained}):
                parts = AH472._components(vertices, tree, {retained, removed})
                removed_ends = set(removed)
                fragments = [p for p in parts if p & removed_ends]
                opposite = [p for p in parts if p not in fragments]
                if len(parts) != 3 or len(fragments) != 2 or len(opposite) != 1:
                    raise AssertionError("Invalid three-component decomposition")
                b_side = opposite[0]
                old_side = set().union(*fragments)
                old_slope = AH472._slope(edge_set, tree, old_side)
                for w_side, u_side in ((fragments[0], fragments[1]),
                                       (fragments[1], fragments[0])):
                    for inserted in sorted(edge_set - tree):
                        if not ((inserted[0] in w_side and inserted[1] in b_side) or
                                (inserted[1] in w_side and inserted[0] in b_side)):
                            continue
                        new_tree = tree - {removed} | {inserted}
                        new_slope = AH472._slope(edge_set, new_tree, set(u_side))
                        change = old_slope - new_slope
                        # Independent exact cut-boundary identity from AH.472.
                        common = edge_set - tree - {inserted}
                        predicted = (sum(AH472._crosses(h, old_side) for h in common)
                                     - sum(AH472._crosses(h, u_side) for h in common))
                        if predicted != change:
                            raise AssertionError("AH.472 identity failed during AH.473 stratification")
                        for bucket in (by_retained[retained], by_removed[removed],
                                       by_inserted[inserted],
                                       by_triple[(retained, removed, inserted)]):
                            _add(bucket, change)
                        total += 1

    def edge_rows(data):
        return [{"edge": list(edge), **_serial(bucket)}
                for edge, bucket in sorted(data.items())]

    triple_rows = [
        {"retained": list(key[0]), "removed": list(key[1]),
         "inserted": list(key[2]), **_serial(bucket)}
        for key, bucket in sorted(by_triple.items())
    ]
    return {
        "vertices": len(vertices), "edges": len(weights),
        "spanning_trees": len(records), "witnesses": total,
        "retained_edge_strata": edge_rows(by_retained),
        "removed_edge_strata": edge_rows(by_removed),
        "inserted_edge_strata": edge_rows(by_inserted),
        "distinct_exchange_triples": len(triple_rows),
        "exchange_triples": triple_rows,
        "global_change_histogram": dict(sorted(
            sum((b["histogram"] for b in by_triple.values()), Counter()).items(),
            key=lambda x: int(x[0]))),
        "all_identities_rechecked": True,
        "baseline_mst_cost": baseline["mst_cost"],
        "baseline_mst_count": baseline["mst_count"],
        "interpretation_limit": "Exact descriptive census of basis exchanges in the auxiliary graph; not a probabilistic law or a knot/link invariant."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
