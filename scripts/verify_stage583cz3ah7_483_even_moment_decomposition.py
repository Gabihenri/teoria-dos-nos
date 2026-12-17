#!/usr/bin/env python3
"""AH.7.483: exact even-moment decomposition by incidence class."""
import importlib.util
import json
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7482", HERE / "verify_stage583cz3ah7_482_classwise_laurent_decomposition.py"
)
AH482 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH482)

ORDERS = (2, 4, 6, 8)
EXPECTED_GLOBAL = {
    2: 6371488,
    4: 112033888,
    6: 2855399008,
    8: 92571596128,
}


def _moment(hist, order):
    return sum((int(d) ** order) * int(n) for d, n in hist.items())


def _fraction(numerator, denominator):
    return str(Fraction(numerator, denominator))


def verify():
    source = AH482.AH478.verify()
    rows = source["endpoint_incidence_profiles"]
    classes = {
        tuple(row["signature_ef_eg_fg_union"]): {
            "count": int(row["count"]),
            "histogram": {str(int(d)): int(n) for d, n in row["histogram"].items()},
        }
        for row in rows
    }
    if len(classes) != 8:
        raise AssertionError("Expected eight incidence classes")

    class_moments = {}
    global_moments = {k: 0 for k in ORDERS}
    for signature, row in sorted(classes.items()):
        values = {k: _moment(row["histogram"], k) for k in ORDERS}
        class_moments[signature] = values
        for k in ORDERS:
            global_moments[k] += values[k]

    if global_moments != EXPECTED_GLOBAL:
        raise AssertionError("Classwise even moments do not reproduce AH.481")

    pair_data = []
    seen = set()
    for signature in sorted(classes):
        if signature in seen:
            continue
        a, b, c, u = signature
        reverse = (b, a, c, u)
        if reverse not in classes:
            raise AssertionError("Missing reversal partner")
        seen.update((signature, reverse))
        if signature != reverse:
            left, right = class_moments[signature], class_moments[reverse]
            if any(left[k] != right[k] for k in ORDERS):
                raise AssertionError("Even moments differ across reversal pair")
            pair_data.append({
                "first_signature": list(signature),
                "reverse_signature": list(reverse),
                "count_each": classes[signature]["count"],
                "moments_each": {str(k): left[k] for k in ORDERS},
                "pair_moment_sums": {str(k): left[k] + right[k] for k in ORDERS},
            })
        else:
            hist = classes[signature]["histogram"]
            if any(_moment(hist, k) != class_moments[signature][k] for k in ORDERS):
                raise AssertionError("Self-reversing class moment inconsistency")

    if len(pair_data) != 2:
        raise AssertionError("Expected two non-self-reversing class pairs")

    contributions = {}
    for signature, values in sorted(class_moments.items()):
        key = ",".join(map(str, signature))
        contributions[key] = {
            "count": classes[signature]["count"],
            "moments": {str(k): values[k] for k in ORDERS},
            "share_of_global_moment": {
                str(k): _fraction(values[k], global_moments[k]) for k in ORDERS
            },
        }

    return {
        "valid_directed_exchanges": int(source["valid_tree_exchange_witnesses"]),
        "incidence_class_count": len(classes),
        "global_even_moments": {str(k): global_moments[k] for k in ORDERS},
        "class_even_moment_contributions": contributions,
        "reverse_pairs_even_moment_audit": pair_data,
        "all_reverse_pairs_have_equal_even_moments": True,
        "classwise_moments_sum_to_global": True,
        "share_values_are_exact_rationals": True,
        "interpretation_limit": "Exact moment decomposition of the finite auxiliary spanning-tree exchange census; not a knot/link invariant or probability distribution."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
