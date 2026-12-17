#!/usr/bin/env python3
"""AH.7.503: test whether signature totals depend only on Hamming weight."""
import importlib.util
from collections import defaultdict
from pathlib import Path
HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7494", HERE / "verify_stage583cz3ah7_494_serialization_cost.py"
)
AH494 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH494)


def verify():
    joint, total = AH494.build_histograms()
    totals = {tuple(sig): sum(hist.values()) for sig, hist in joint.items()}
    grouped = defaultdict(list)
    for sig, count in totals.items():
        grouped[sum(sig[:3])].append((sig, count))
    expected = {0: 50352, 1: 112728, 2: 124248, 3: 67416}
    for weight, entries in grouped.items():
        values = {count for _, count in entries}
        if len(values) != 1:
            raise AssertionError(f"Totals vary within Hamming weight {weight}: {entries}")
        if values != {expected[weight]}:
            raise AssertionError(f"Unexpected total for weight {weight}: {values}")
    if len(totals) != 8 or sum(totals.values()) != total or total != 828696:
        raise AssertionError("Signature census incomplete or total mismatch")
    return {
        "signature_totals": [{"signature": list(s), "hamming_weight": sum(s[:3]), "count": n}
                             for s, n in sorted(totals.items())],
        "totals_by_hamming_weight": {str(k): expected[k] for k in sorted(expected)},
        "verified_equalities": "For each k in {0,1,2,3}, all signatures with alpha+beta+gamma=k have equal total multiplicity.",
        "total_exchanges": total,
        "interpretation": "Exact empirical regularity of the finite AH.494 census. A structural S3 or orbit explanation remains unproved.",
        "scope": "Auxiliary incidence-swap census, not a knot/link invariant."
    }


if __name__ == "__main__":
    import json
    print(json.dumps(verify(), sort_keys=True))

# Exact finite-census check; structural symmetry remains conjectural.
