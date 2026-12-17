#!/usr/bin/env python3
"""AH.7.482: decompose Laurent reciprocity by endpoint-incidence class."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7478", HERE / "verify_stage583cz3ah7_478_valid_exchange_stratification.py"
)
AH478 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH478)


def _moments(hist, orders=(1, 2, 3, 4)):
    return {str(k): sum((int(d) ** k) * int(n) for d, n in hist.items())
            for k in orders}


def _poly(hist):
    return {str(int(d)): int(n) for d, n in sorted(hist.items(), key=lambda x: int(x[0]))}


def verify():
    source = AH478.verify()
    rows = source["endpoint_incidence_profiles"]
    classes = {
        tuple(row["signature_ef_eg_fg_union"]): {
            "count": int(row["count"]),
            "histogram": {str(int(d)): int(n) for d, n in row["histogram"].items()},
        }
        for row in rows
    }
    if len(classes) != 8:
        raise AssertionError("Expected eight endpoint-incidence classes")

    paired = []
    self_reversing = []
    seen = set()
    class_results = {}
    for signature in sorted(classes):
        if signature in seen:
            continue
        a, b, c, u = signature
        reverse_signature = (b, a, c, u)
        if reverse_signature not in classes:
            raise AssertionError(f"Missing reverse incidence class {reverse_signature}")
        left, right = classes[signature], classes[reverse_signature]
        if left["count"] != right["count"]:
            raise AssertionError("Reverse classes have unequal cardinalities")
        reflected = {str(-int(d)): n for d, n in left["histogram"].items()}
        if reflected != right["histogram"]:
            raise AssertionError(f"Class histograms fail exact reflection: {signature}")

        key = ",".join(map(str, signature))
        class_results[key] = {
            "count": left["count"],
            "laurent_coefficients": _poly(left["histogram"]),
            "moments_1_to_4": _moments(left["histogram"]),
            "reverse_signature": list(reverse_signature),
        }
        seen.add(signature)
        seen.add(reverse_signature)
        if signature == reverse_signature:
            self_reversing.append(list(signature))
        else:
            paired.append({"first": list(signature), "reverse": list(reverse_signature),
                           "count_each": left["count"]})

    summed = {}
    for row in classes.values():
        for d, n in row["histogram"].items():
            summed[d] = summed.get(d, 0) + n
    global_hist = {str(int(d)): int(n) for d, n in source["global_delta_histogram"].items()}
    if summed != global_hist:
        raise AssertionError("Sum of class Laurent polynomials differs from global polynomial")

    if len(self_reversing) != 4 or len(paired) != 2:
        raise AssertionError("Unexpected decomposition into self-reversing and paired classes")

    global_moments = _moments(global_hist, orders=(1, 2, 3, 4))
    pairwise_even = {}
    for pair in paired:
        first = tuple(pair["first"])
        second = tuple(pair["reverse"])
        h1, h2 = classes[first]["histogram"], classes[second]["histogram"]
        pairwise_even[",".join(map(str, first)) + "<->" + ",".join(map(str, second))] = {
            str(k): _moments(h1, (k,))[str(k)] + _moments(h2, (k,))[str(k)]
            for k in (2, 4)
        }

    return {
        "valid_directed_exchanges": int(source["valid_tree_exchange_witnesses"]),
        "incidence_class_count": len(classes),
        "self_reversing_class_count": len(self_reversing),
        "self_reversing_classes": self_reversing,
        "reverse_class_pair_count": len(paired),
        "reverse_class_pairs": paired,
        "class_laurent_data": class_results,
        "sum_of_class_polynomials_equals_global": True,
        "global_histogram": global_hist,
        "global_moments_orders_1_to_4": global_moments,
        "even_moment_pair_sums": pairwise_even,
        "global_reciprocity_decomposes_classwise": True,
        "interpretation_limit": "Classwise decomposition of a finite auxiliary spanning-tree exchange census; not a knot/link invariant or probability distribution."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
