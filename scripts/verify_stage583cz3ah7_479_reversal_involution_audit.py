#!/usr/bin/env python3
"""AH.7.479: audit reversal involution on corrected valid exchange incidence classes."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7478", HERE / "verify_stage583cz3ah7_478_valid_exchange_stratification.py"
)
AH478 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH478)


def verify():
    source = AH478.verify()
    profiles = {
        tuple(row["signature_ef_eg_fg_union"]): row
        for row in source["endpoint_incidence_profiles"]
    }
    checked_pairs = []
    self_reversing = []
    paired_classes = set()
    for signature, row in sorted(profiles.items()):
        a, b, c, u = signature
        reverse_signature = (b, a, c, u)
        if reverse_signature not in profiles:
            raise AssertionError(
                f"Reverse incidence class missing: {signature} -> {reverse_signature}"
            )
        reverse = profiles[reverse_signature]
        if row["count"] != reverse["count"]:
            raise AssertionError("Reverse incidence classes have different cardinalities")
        expected_reverse_hist = {
            str(-int(delta)): count for delta, count in row["histogram"].items()
        }
        if reverse["histogram"] != expected_reverse_hist:
            raise AssertionError(
                f"Reverse histograms disagree for {signature} and {reverse_signature}"
            )
        if signature == reverse_signature:
            if row["histogram"] != expected_reverse_hist or row["signed_sum"] != 0:
                raise AssertionError("Self-reversing class is not histogram-symmetric")
            self_reversing.append(list(signature))
        else:
            paired_classes.add(tuple(sorted((signature, reverse_signature))))
        checked_pairs.append({
            "signature": list(signature),
            "reverse_signature": list(reverse_signature),
            "witnesses_each": row["count"],
            "histograms_are_reflections": True,
            "self_reversing_class": signature == reverse_signature,
        })

    directed = source["valid_tree_exchange_witnesses"]
    if directed % 2:
        raise AssertionError("Directed valid exchange count must be even")
    return {
        "valid_directed_exchanges": directed,
        "reverse_pairs": directed // 2,
        "incidence_class_count": len(profiles),
        "self_reversing_classes": self_reversing,
        "paired_class_pairs": [
            [list(a), list(b)] for a, b in sorted(paired_classes)
        ],
        "class_pair_checks": checked_pairs,
        "all_reverse_classes_exist": True,
        "all_reverse_histograms_are_reflections": True,
        "all_self_reversing_histograms_are_symmetric": True,
        "interpretation_limit": "Exact involution on valid directed spanning-tree exchanges in the auxiliary graph; not a knot/link invariant or probabilistic law."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
