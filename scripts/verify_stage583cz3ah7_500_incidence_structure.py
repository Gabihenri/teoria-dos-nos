#!/usr/bin/env python3
"""AH.7.500: structural classification and reversal symmetry of the eight census classes."""
import itertools
import json
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7494", HERE / "verify_stage583cz3ah7_494_serialization_cost.py"
)
AH494 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH494)


def theoretical_signatures():
    # The three edges join component pairs U-B, U-W, and W-B.
    return {
        (a, b, c, 6 - a - b - c)
        for a, b, c in itertools.product((0, 1), repeat=3)
    }


def verify():
    joint, total = AH494.build_histograms()
    expected = theoretical_signatures()
    actual = set(joint)
    if actual != expected:
        raise AssertionError(
            f"Observed incidence signatures differ from the 8 structural patterns: "
            f"missing={sorted(expected-actual)}, extra={sorted(actual-expected)}"
        )

    classes = []
    transpose_checks = 0
    for signature in sorted(actual):
        alpha, beta, gamma, union_size = signature
        if any(v not in (0, 1) for v in (alpha, beta, gamma)):
            raise AssertionError("Distinct simple edges may share at most one endpoint")
        if union_size != 6 - alpha - beta - gamma:
            raise AssertionError("Union-size identity failed")

        histogram = joint[signature]
        reverse_signature = (beta, alpha, gamma, union_size)
        if reverse_signature not in joint:
            raise AssertionError("Reversal partner class is missing")
        transposed = {(y, x): count for (x, y), count in histogram.items()}
        if transposed != dict(joint[reverse_signature]):
            raise AssertionError(
                f"Histogram reversal symmetry failed for {signature}"
            )
        transpose_checks += 1
        classes.append({
            "signature": list(signature),
            "directed_exchanges": sum(histogram.values()),
            "support_terms": len(histogram),
            "self_reverse_class": signature == reverse_signature,
            "reverse_partner": list(reverse_signature),
        })

    if total != 828696 or sum(c["directed_exchanges"] for c in classes) != total:
        raise AssertionError("Global directed-exchange census mismatch")
    self_classes = sum(c["self_reverse_class"] for c in classes)
    paired_classes = len(classes) - self_classes
    if (self_classes, paired_classes) != (4, 4):
        raise AssertionError("Expected four self-reverse classes and two paired class pairs")

    return {
        "valid_directed_exchanges": total,
        "incidence_classes": len(classes),
        "theoretical_patterns": len(expected),
        "all_theoretical_patterns_observed": actual == expected,
        "self_reverse_classes": self_classes,
        "paired_classes": paired_classes,
        "class_reversal_transpose_checks": transpose_checks,
        "classes": classes,
        "structural_identity": "signature=(alpha,beta,gamma,6-alpha-beta-gamma), alpha,beta,gamma in {0,1}",
        "scope": "Structural classification of the U-B, U-W, W-B edge triple and exact reversal symmetry in the finite AH.494 census; not a knot/link invariant."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
