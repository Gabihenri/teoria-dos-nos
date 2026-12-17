#!/usr/bin/env python3
"""AH.7.501: lossless orbit compression of AH.494 histograms under reversal."""
import gzip
import importlib.util
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7494", HERE / "verify_stage583cz3ah7_494_serialization_cost.py"
)
AH494 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH494)


def compact(obj):
    return json.dumps(obj, separators=(",", ":"), sort_keys=True).encode("utf-8")


def transpose(hist):
    return Counter({(y, x): count for (x, y), count in hist.items()})


def encode(joint):
    classes = []
    seen = set()
    for sig in sorted(joint):
        if sig in seen:
            continue
        a, b, g, u = sig
        rev = (b, a, g, u)
        hist = joint[sig]
        if sig == rev:
            if transpose(hist) != hist:
                raise AssertionError(f"Self-reverse histogram is not symmetric: {sig}")
            terms = [[x, y, c] for (x, y), c in sorted(hist.items()) if x <= y]
            mode = "symmetric-upper-triangle"
            seen.add(sig)
        else:
            if rev not in joint or transpose(hist) != joint[rev]:
                raise AssertionError(f"Reversal pair mismatch: {sig}")
            # Deterministic representative: lexicographically smaller signature.
            if rev < sig:
                continue
            terms = [[x, y, c] for (x, y), c in sorted(hist.items())]
            mode = "paired-full"
            seen.update((sig, rev))
        classes.append({
            "s": list(sig), "mode": mode, "terms": terms,
            "support": len(hist), "stored_terms": len(terms)
        })
    return {"v": 1, "reversal": "swap-alpha-beta-and-transpose-x-y", "classes": classes}


def decode(obj):
    result = {}
    for item in obj["classes"]:
        sig = tuple(item["s"])
        a, b, g, u = sig
        rev = (b, a, g, u)
        hist = Counter({(x, y): c for x, y, c in item["terms"]})
        if item["mode"] == "symmetric-upper-triangle":
            if sig != rev:
                raise AssertionError("Symmetric mode used for a non-fixed signature")
            for (x, y), c in list(hist.items()):
                if x != y:
                    hist[(y, x)] = c
            if len(hist) != item["support"]:
                raise AssertionError("Symmetric support count mismatch")
            result[sig] = hist
        elif item["mode"] == "paired-full":
            if sig == rev:
                raise AssertionError("Paired mode used for a fixed signature")
            if len(hist) != item["support"]:
                raise AssertionError("Paired support count mismatch")
            result[sig] = hist
            result[rev] = transpose(hist)
        else:
            raise AssertionError("Unknown encoding mode")
    return result


def verify():
    joint, total = AH494.build_histograms()
    encoded = encode(joint)
    reconstructed = decode(encoded)
    if reconstructed != {s: Counter(h) for s, h in joint.items()}:
        raise AssertionError("Lossless reversal reconstruction failed")
    baseline = {
        "v": 1,
        "classes": [
            {"s": list(sig), "t": [[x, y, c] for (x, y), c in sorted(joint[sig].items())]}
            for sig in sorted(joint)
        ],
    }
    raw_base = compact(baseline)
    raw_new = compact(encoded)
    gz_base = gzip.compress(raw_base, mtime=0)
    gz_new = gzip.compress(raw_new, mtime=0)
    original_terms = sum(len(h) for h in joint.values())
    stored_terms = sum(c["stored_terms"] for c in encoded["classes"])
    if total != 828696 or len(joint) != 8 or len(encoded["classes"]) != 6:
        raise AssertionError("Unexpected census or orbit count")
    return {
        "valid_directed_exchanges": total,
        "classes_original": len(joint),
        "classes_stored": len(encoded["classes"]),
        "original_support_terms": original_terms,
        "stored_terms": stored_terms,
        "term_reduction": original_terms - stored_terms,
        "json_bytes_baseline": len(raw_base),
        "json_bytes_reversal": len(raw_new),
        "json_savings_bytes": len(raw_base) - len(raw_new),
        "json_savings_fraction": (len(raw_base)-len(raw_new))/len(raw_base),
        "gzip_bytes_baseline": len(gz_base),
        "gzip_bytes_reversal": len(gz_new),
        "gzip_savings_bytes": len(gz_base) - len(gz_new),
        "gzip_savings_fraction": (len(gz_base)-len(gz_new))/len(gz_base),
        "exact_reconstruction": True,
        "scope": "Lossless coding of the finite AH.494 histograms using verified reversal symmetry; not a knot/link invariant or universal compression claim."
    }, encoded


if __name__ == "__main__":
    summary, encoded = verify()
    print(json.dumps({"summary": summary, "encoding": encoded}, sort_keys=True))
