#!/usr/bin/env python3
"""AH.7.474: classify exchange sensitivity by endpoint-incidence pattern."""
import importlib.util
import json
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7473", HERE / "verify_stage583cz3ah7_473_stratified_exchange_sensitivity.py"
)
AH473 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH473)


def classify(result):
    groups = defaultdict(Counter)
    role_counts = Counter()
    for row in result["exchange_triples"]:
        e, f, g = map(set, (row["retained"], row["removed"], row["inserted"]))
        ef, eg, fg = len(e & f), len(e & g), len(f & g)
        union_size = len(e | f | g)
        key = (ef, eg, fg, union_size)
        hist = groups[key]
        for delta, count in row["histogram"].items():
            hist[int(delta)] += count
        role_counts[key] += row["count"]

    classes = []
    for key in sorted(groups):
        hist = groups[key]
        total = sum(hist.values())
        negative = sum(n for d, n in hist.items() if d < 0)
        zero = hist[0]
        positive = sum(n for d, n in hist.items() if d > 0)
        classes.append({
            "endpoint_intersections_ef_eg_fg": list(key[:3]),
            "distinct_vertices_in_triple": key[3],
            "witnesses": total,
            "negative": negative,
            "zero": zero,
            "positive": positive,
            "signed_sum": sum(d * n for d, n in hist.items()),
            "minimum": min(hist),
            "maximum": max(hist),
            "histogram": {str(d): hist[d] for d in sorted(hist)},
            "sign_balance": "balanced" if negative == positive else (
                "negative-dominant" if negative > positive else "positive-dominant"
            ),
        })
    return {
        "witnesses": sum(x["witnesses"] for x in classes),
        "incidence_pattern_count": len(classes),
        "classes": classes,
        "all_classes_mixed_sign_or_zero": all(
            x["negative"] > 0 and x["positive"] > 0 and x["zero"] > 0
            for x in classes
        ),
        "triangle_pattern_symmetric_histogram": next(
            (x["histogram"] == {str(-int(d)): n for d, n in x["histogram"].items()}
             for x in classes
             if x["endpoint_intersections_ef_eg_fg"] == [1, 1, 1]
             and x["distinct_vertices_in_triple"] == 3), False
        ),
        "interpretation_limit": "Endpoint-incidence stratification of exact spanning-tree exchanges in the auxiliary graph; descriptive, not probabilistic, causal or topological."
    }


def verify():
    source = AH473.verify()
    classified = classify(source)
    if classified["witnesses"] != source["witnesses"]:
        raise AssertionError("Incidence classes do not conserve AH.473 witnesses")
    if classified["incidence_pattern_count"] != 9:
        raise AssertionError("Unexpected endpoint-incidence pattern count")
    return classified


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
