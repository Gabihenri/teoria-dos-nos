#!/usr/bin/env python3
"""AH.7.481: exact Laurent generating function and reciprocal symmetry."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7480", HERE / "verify_stage583cz3ah7_480_odd_moment_cancellation.py"
)
AH480 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH480)

EXPECTED_POSITIVE = {
    1: 84512, 2: 94504, 3: 91136, 4: 50960,
    5: 24848, 6: 10272, 7: 1408, 8: 432,
}
EXPECTED_EVEN_MOMENTS = {
    2: 6371488,
    4: 112033888,
    6: 2855399008,
    8: 92571596128,
}


def verify():
    source = AH480.verify()
    histogram = {int(k): int(v) for k, v in source["global_histogram"].items()}
    if set(histogram) != set(range(-8, 9)):
        raise AssertionError("Unexpected support for the variation histogram")
    if any(histogram[d] != histogram[-d] for d in range(1, 9)):
        raise AssertionError("Histogram is not reciprocal")

    positive = {d: histogram[d] for d in range(1, 9)}
    if positive != EXPECTED_POSITIVE:
        raise AssertionError("Laurent coefficients differ from the homologated census")

    coefficients = {"0": histogram[0]}
    for d in range(1, 9):
        coefficients[str(d)] = histogram[d]
        coefficients[str(-d)] = histogram[-d]

    moments = {
        str(k): sum((d ** k) * count for d, count in histogram.items())
        for k in range(0, 9)
    }
    if int(moments["0"]) != 828696:
        raise AssertionError("P(1) does not equal the number of directed exchanges")
    if any(int(moments[str(k)]) != 0 for k in (1, 3, 5, 7)):
        raise AssertionError("Odd moment did not vanish")
    for k, expected in EXPECTED_EVEN_MOMENTS.items():
        if int(moments[str(k)]) != expected:
            raise AssertionError(f"Unexpected even moment of order {k}")

    return {
        "directed_valid_exchanges": int(moments["0"]),
        "support_min": min(histogram),
        "support_max": max(histogram),
        "laurent_coefficients": coefficients,
        "positive_exponent_coefficients": {str(k): v for k, v in positive.items()},
        "reciprocal_identity_P_z_equals_P_z_inverse": True,
        "odd_moments_orders_1_3_5_7": {str(k): int(moments[str(k)]) for k in (1, 3, 5, 7)},
        "even_moments_orders_2_4_6_8": {str(k): int(moments[str(k)]) for k in (2, 4, 6, 8)},
        "P_at_1_equals_828696": True,
        "interpretation_limit": "Exact Laurent generating function of the finite auxiliary spanning-tree exchange census; not a knot/link invariant or probability distribution."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
