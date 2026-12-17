#!/usr/bin/env python3
"""AH.7.480: audit global cancellation of odd observables under exchange reversal."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7478", HERE / "verify_stage583cz3ah7_478_valid_exchange_stratification.py"
)
AH478 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH478)


def _moments(histogram, max_order=7):
    return {
        str(k): sum((int(delta) ** k) * count
                    for delta, count in histogram.items())
        for k in range(1, max_order + 1)
    }


def verify():
    source = AH478.verify()
    global_hist = source["global_delta_histogram"]
    global_moments = _moments(global_hist)
    if any(int(global_moments[str(k)]) != 0 for k in (1, 3, 5, 7)):
        raise AssertionError("An odd global moment failed to cancel")

    class_rows = source["endpoint_incidence_profiles"]
    classes = {
        tuple(row["signature_ef_eg_fg_union"]): row
        for row in class_rows
    }
    class_moments = {}
    for signature, row in sorted(classes.items()):
        moments = _moments(row["histogram"])
        class_moments[",".join(map(str, signature))] = moments
        a, b, c, u = signature
        reverse = classes[(b, a, c, u)]
        reverse_moments = _moments(reverse["histogram"])
        for k in (1, 3, 5, 7):
            if int(reverse_moments[str(k)]) != -int(moments[str(k)]):
                raise AssertionError("Odd moments do not cancel across reverse classes")
        if a == b and any(int(moments[str(k)]) != 0 for k in (1, 3, 5, 7)):
            raise AssertionError("Self-reversing class has a nonzero odd moment")

    if any(global_hist.get(str(-int(d)), 0) != n
           for d, n in global_hist.items()):
        raise AssertionError("Global histogram is not symmetric")

    return {
        "valid_directed_exchanges": source["valid_tree_exchange_witnesses"],
        "reverse_pairs": source["valid_tree_exchange_witnesses"] // 2,
        "global_histogram": global_hist,
        "global_moments_orders_1_to_7": global_moments,
        "all_odd_global_moments_through_order_7_vanish": True,
        "incidence_class_count": len(classes),
        "class_moments_orders_1_to_7": class_moments,
        "all_self_reversing_classes_have_zero_odd_moments": True,
        "all_reverse_class_odd_moments_cancel": True,
        "global_histogram_is_symmetric": True,
        "interpretation_limit": "Finite-set cancellation identity for directed spanning-tree exchanges; not a probabilistic law or a knot/link invariant."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
