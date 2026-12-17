#!/usr/bin/env python3
"""AH.7.505: lossless S3-orbit encoding of the AH.504 three-boundary census."""
import gzip
import importlib.util
import itertools
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7504", HERE / "verify_stage583cz3ah7_504_s3_boundary_census.py"
)
AH504 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH504)


def _json_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode("utf-8")


def _hist_payload(hist):
    return [[list(coord), count] for coord, count in sorted(hist.items())]


def encode_and_verify():
    joint, total = AH504.build_three_boundary_histograms()
    signatures = sorted(joint)
    permutations = list(itertools.permutations(range(3)))
    representatives = sorted({tuple(sorted(sig[:3])) + (sig[3],) for sig in signatures})

    # Store one histogram for each Hamming-weight orbit.
    stored = {}
    for rep in representatives:
        if rep not in joint:
            raise AssertionError(f"Canonical representative missing: {rep}")
        stored[rep] = _hist_payload(joint[rep])

    reconstruction = {}
    rebuilt = {}
    for sig in signatures:
        rep = tuple(sorted(sig[:3])) + (sig[3],)
        matches = [
            perm for perm in permutations
            if tuple(rep[i] for i in perm) == sig[:3]
        ]
        if not matches:
            raise AssertionError(f"No S3 permutation maps {rep} to {sig}")
        perm = matches[0]
        source = joint[rep]
        target = {
            tuple(coord[i] for i in perm): count
            for coord, count in source.items()
        }
        if target != joint[sig]:
            raise AssertionError(f"Lossless orbit reconstruction failed for {sig}")
        rebuilt[sig] = target
        reconstruction[",".join(map(str, sig))] = {
            "representative": list(rep),
            "coordinate_permutation": list(perm),
        }

    if rebuilt != joint:
        raise AssertionError("Full eight-class reconstruction is not exact")

    full_payload = {
        "format": "AH.504-full-three-boundary-census-v1",
        "classes": {
            ",".join(map(str, sig)): _hist_payload(joint[sig])
            for sig in signatures
        },
    }
    orbit_payload = {
        "format": "AH.505-s3-orbit-three-boundary-census-v1",
        "representatives": {
            ",".join(map(str, rep)): stored[rep]
            for rep in representatives
        },
        "reconstruction": reconstruction,
    }
    full_raw = _json_bytes(full_payload)
    orbit_raw = _json_bytes(orbit_payload)
    full_gz = gzip.compress(full_raw, mtime=0)
    orbit_gz = gzip.compress(orbit_raw, mtime=0)
    full_terms = sum(len(hist) for hist in joint.values())
    stored_terms = sum(len(hist) for hist in stored.values())

    return {
        "valid_directed_exchanges": total,
        "incidence_classes": len(signatures),
        "s3_orbits": len(representatives),
        "full_support_terms": full_terms,
        "stored_support_terms": stored_terms,
        "support_term_reduction": full_terms - stored_terms,
        "support_term_reduction_percent": round(
            100 * (full_terms - stored_terms) / full_terms, 6
        ),
        "exact_reconstruction": True,
        "representatives": [list(rep) for rep in representatives],
        "full_json_bytes": len(full_raw),
        "orbit_json_bytes": len(orbit_raw),
        "json_bytes_saved": len(full_raw) - len(orbit_raw),
        "json_savings_percent": round(
            100 * (len(full_raw) - len(orbit_raw)) / len(full_raw), 6
        ),
        "full_gzip_bytes": len(full_gz),
        "orbit_gzip_bytes": len(orbit_gz),
        "gzip_bytes_saved": len(full_gz) - len(orbit_gz),
        "gzip_savings_percent": round(
            100 * (len(full_gz) - len(orbit_gz)) / len(full_gz), 6
        ),
        "accounting": "Both JSON payloads include format tags, all class/representative keys, and complete reconstruction metadata; gzip uses mtime=0.",
        "scope": "Lossless encoding of this finite auxiliary spanning-tree exchange census; not a knot/link invariant or a universal compression theorem.",
    }


if __name__ == "__main__":
    print(json.dumps(encode_and_verify(), sort_keys=True))
