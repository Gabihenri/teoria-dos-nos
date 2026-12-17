#!/usr/bin/env python3
"""AH.7.493: exact fixed-width key-cost comparison for the radix encoding."""
import importlib.util
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7492", HERE / "verify_stage583cz3ah7_492_lossless_radix_encoding.py"
)
AH492 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH492)


def verify():
    d = AH492.verify()
    mx, my = d["max_first_coordinate"], d["max_second_coordinate"]
    base = d["radix_base"]
    max_n = d["encoded_max_exponent"]
    count = d["joint_pair_support_summed_over_classes"]
    bivariate_bits = math.ceil(math.log2(mx + 1)) + math.ceil(math.log2(my + 1))
    radix_bits = math.ceil(math.log2(max_n + 1))
    saved_per_key = bivariate_bits - radix_bits
    total_saved = count * saved_per_key
    if (mx, my, base, max_n, count) != (9, 9, 10, 93, 348):
        raise AssertionError("AH.492 census bounds changed; revisit cost model")
    if (bivariate_bits, radix_bits, total_saved) != (8, 7, 348):
        raise AssertionError("Unexpected fixed-width key-cost comparison")
    return {
        "support_keys_summed_over_classes": count,
        "max_x": mx,
        "max_y": my,
        "radix_base": base,
        "max_radix_exponent": max_n,
        "bivariate_fixed_width_bits_per_key": bivariate_bits,
        "radix_fixed_width_bits_per_key": radix_bits,
        "saved_bits_per_key": saved_per_key,
        "total_saved_bits": total_saved,
        "total_saved_bytes_equivalent": total_saved / 8,
        "multiplicity_and_class_metadata_included": False,
        "claim_scope": "Ideal fixed-width key payload only; no claim about JSON, CSV, database or compressed-file size.",
        "conclusion": "For the observed bounds, radix keys need 7 bits instead of 8 bits per support pair, saving 348 ideal payload bits over 348 keys.",
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
