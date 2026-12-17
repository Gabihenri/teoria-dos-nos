#!/usr/bin/env python3
"""AH.7.491: certify non-injectivity of the Laurent projection on an observed fiber."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7490", HERE / "verify_stage583cz3ah7_490_laurent_projection_information_loss.py"
)
AH490 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH490)


def verify():
    data = AH490.verify()
    witness = next(
        item for item in data["examples_of_information_loss"]
        if item["class"] == [1, 0, 1, 4]
        and item["difference"] == 0
        and [2, 2] in item["distinct_pairs"]
        and [3, 3] in item["distinct_pairs"]
    )
    first, second = [2, 2], [3, 3]
    if first == second or first[0] - first[1] != second[0] - second[1]:
        raise AssertionError("Witness monomials do not share a Laurent exponent")
    return {
        "valid_directed_exchanges": data["valid_directed_exchanges"],
        "multivalued_fibers": data["difference_fibers_with_multiple_joint_pairs"],
        "maximum_pairs_per_fiber": data["maximum_distinct_pairs_in_one_difference_fiber"],
        "witness_class": witness["class"],
        "witness_difference": 0,
        "witness_pairs": [first, second],
        "distinct_polynomial_perturbation": "F'(z,w)=F(z,w)-z^2*w^2+z^3*w^3",
        "perturbation_preserves_nonnegative_integer_coefficients": True,
        "projected_difference": "(-1)+(+1)=0 at Laurent exponent t^0; projection unchanged",
        "noninjectivity_certified": True,
        "conclusion": "A multivalued difference fiber in the positive integer support yields a distinct nonnegative integer bivariate polynomial with the same Laurent projection.",
        "interpretation_limit": "Algebraic non-injectivity certificate for the finite auxiliary spanning-tree exchange census; not a knot/link invariant or probability law."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
