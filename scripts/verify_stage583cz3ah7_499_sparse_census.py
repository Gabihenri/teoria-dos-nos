#!/usr/bin/env python3
"""AH.7.499: apply sparse combinadic ranking to the real AH.494 census."""
import base64
import gzip
import importlib.util
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH494 = load_module("ah7494", "verify_stage583cz3ah7_494_serialization_cost.py")
AH498 = load_module("ah7498", "verify_stage583cz3ah7_498_sparse_combinadic.py")


def rank_bytes(value, cardinality):
    bits = (cardinality - 1).bit_length()
    width = (bits + 7) // 8
    return base64.b64encode(value.to_bytes(width, "big")).decode("ascii")


def compact_json_bytes(obj):
    return json.dumps(obj, separators=(",", ":"), sort_keys=True).encode("utf-8")


def verify():
    joint, total = AH494.build_histograms()
    if total != 828696 or len(joint) != 8:
        raise AssertionError("AH.494 census dimensions changed")
    base = 10
    universe_size = 100
    radix_classes = []
    sparse_classes = []
    aggregate_support = 0
    sum_rank_bits = 0
    max_x = max_y = 0

    for signature in sorted(joint):
        histogram = joint[signature]
        if not histogram:
            raise AssertionError("Empty incidence class is outside this protocol")
        for (x, y), multiplicity in histogram.items():
            if not (0 <= x < base and 0 <= y < base):
                raise AssertionError("Coordinate outside the certified 10x10 universe")
            max_x, max_y = max(max_x, x), max(max_y, y)
        # AH.498 requires the support indices in increasing universe order.
        entries = sorted(
            (x + base * y, multiplicity)
            for (x, y), multiplicity in histogram.items()
        )
        radix_terms = [[index, multiplicity] for index, multiplicity in entries]

        encoded = AH498.encode_sparse_histogram(entries, universe_size)
        decoded = AH498.decode_sparse_histogram(encoded, universe_size)
        if decoded != tuple(entries):
            raise AssertionError(f"Sparse reconstruction failed for class {signature}")

        # Reconstruct the original bivariate histogram from decoded universe indices.
        recovered = {}
        for index, multiplicity in decoded:
            x, y = index % base, index // base
            recovered[(x, y)] = multiplicity
        if recovered != dict(histogram):
            raise AssertionError(f"Coordinate reconstruction failed for class {signature}")

        s = len(entries)
        T = sum(m for _, m in entries)
        support_cardinality = math.comb(universe_size, s)
        multiplicity_cardinality = math.comb(T - 1, s - 1)
        support_bits = (support_cardinality - 1).bit_length()
        multiplicity_bits = (multiplicity_cardinality - 1).bit_length()
        sum_rank_bits += support_bits + multiplicity_bits
        aggregate_support += s

        sparse_classes.append({
            "s": list(signature),
            "k": s,
            "T": T,
            "sr": rank_bytes(encoded["support_rank"], support_cardinality),
            "mr": rank_bytes(encoded["multiplicity_rank"], multiplicity_cardinality),
        })
        radix_classes.append({"s": list(signature), "t": radix_terms})

    if (max_x, max_y) != (9, 9):
        raise AssertionError("AH.492 coordinate maxima changed")
    if aggregate_support != 348:
        raise AssertionError("AH.494 aggregate support changed")

    radix_object = {"v": 1, "base": base, "classes": radix_classes}
    sparse_object = {
        "v": 1,
        "universe_size": universe_size,
        "coordinate_base": base,
        "indexing": "x+base*y",
        "classes": sparse_classes,
    }
    radix_raw = compact_json_bytes(radix_object)
    sparse_raw = compact_json_bytes(sparse_object)
    radix_gzip = gzip.compress(radix_raw, mtime=0)
    sparse_gzip = gzip.compress(sparse_raw, mtime=0)

    return {
        "valid_directed_exchanges": total,
        "incidence_classes": len(joint),
        "universe_size": universe_size,
        "coordinate_maxima": [max_x, max_y],
        "aggregate_support_terms": aggregate_support,
        "exact_reconstruction_all_classes": True,
        "sum_fixed_width_rank_bits": sum_rank_bits,
        "radix_json_bytes": len(radix_raw),
        "sparse_json_bytes": len(sparse_raw),
        "json_savings_bytes": len(radix_raw) - len(sparse_raw),
        "radix_gzip_bytes": len(radix_gzip),
        "sparse_gzip_bytes": len(sparse_gzip),
        "gzip_savings_bytes": len(radix_gzip) - len(sparse_gzip),
        "sparse_smaller_json": len(sparse_raw) < len(radix_raw),
        "sparse_smaller_gzip": len(sparse_gzip) < len(radix_gzip),
        "scope": "Exact application to the AH.494 auxiliary spanning-tree exchange census and the explicit JSON schemas in this verifier."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
