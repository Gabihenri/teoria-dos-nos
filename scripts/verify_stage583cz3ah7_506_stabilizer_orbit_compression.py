#!/usr/bin/env python3
"""AH.7.506: compress representative histograms by their signature stabilizers."""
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
PERMS = list(itertools.permutations(range(3)))


def _json_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode("utf-8")


def _hist_payload(hist):
    return [[list(coord), count] for coord, count in sorted(hist.items())]


def _representative(sig):
    return tuple(sorted(sig[:3])) + (sig[3],)


def _permute(values, perm):
    return tuple(values[i] for i in perm)


def encode_and_verify():
    joint, total = AH504.build_three_boundary_histograms()
    signatures = sorted(joint)
    representatives = sorted({_representative(sig) for sig in signatures})

    encoded_reps = {}
    stabilizers = {}
    expanded_reps = {}
    stabilizer_term_count = 0

    for rep in representatives:
        hist = joint[rep]
        stabilizer = [p for p in PERMS if _permute(rep[:3], p) == rep[:3]]
        if not stabilizer:
            raise AssertionError(f"Empty stabilizer for {rep}")
        stabilizers[",".join(map(str, rep))] = [list(p) for p in stabilizer]

        orbit_counts = {}
        for coord, count in hist.items():
            orbit = {_permute(coord, p) for p in stabilizer}
            canonical = min(orbit)
            for member in orbit:
                if hist.get(member) != count:
                    raise AssertionError(
                        f"Histogram is not invariant under stabilizer {rep}: {coord}"
                    )
            prior = orbit_counts.setdefault(canonical, count)
            if prior != count:
                raise AssertionError("Multiplicity differs inside stabilizer orbit")

        encoded_reps[rep] = orbit_counts
        stabilizer_term_count += len(orbit_counts)

        expanded = {}
        for canonical, count in orbit_counts.items():
            for p in stabilizer:
                expanded[_permute(canonical, p)] = count
        if expanded != hist:
            raise AssertionError(f"Stabilizer expansion failed for {rep}")
        expanded_reps[rep] = expanded

    reconstruction = {}
    rebuilt = {}
    for sig in signatures:
        rep = _representative(sig)
        matches = [p for p in PERMS if _permute(rep[:3], p) == sig[:3]]
        if not matches:
            raise AssertionError(f"No S3 permutation maps {rep} to {sig}")
        perm = matches[0]
        target = {_permute(coord, perm): count
                  for coord, count in expanded_reps[rep].items()}
        if target != joint[sig]:
            raise AssertionError(f"Full reconstruction failed for signature {sig}")
        rebuilt[sig] = target
        reconstruction[",".join(map(str, sig))] = {
            "representative": list(rep),
            "coordinate_permutation": list(perm),
        }

    if rebuilt != joint:
        raise AssertionError("Reconstruction of all eight classes is not exact")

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
            ",".join(map(str, rep)): _hist_payload(joint[rep])
            for rep in representatives
        },
        "reconstruction": reconstruction,
    }
    stabilizer_payload = {
        "format": "AH.506-s3-stabilizer-orbit-census-v1",
        "representatives": {
            ",".join(map(str, rep)): _hist_payload(encoded_reps[rep])
            for rep in representatives
        },
        "stabilizers": stabilizers,
        "reconstruction": reconstruction,
    }

    full_raw = _json_bytes(full_payload)
    orbit_raw = _json_bytes(orbit_payload)
    stab_raw = _json_bytes(stabilizer_payload)
    full_gz = gzip.compress(full_raw, mtime=0)
    orbit_gz = gzip.compress(orbit_raw, mtime=0)
    stab_gz = gzip.compress(stab_raw, mtime=0)
    full_terms = sum(len(hist) for hist in joint.values())
    orbit_terms = sum(len(joint[rep]) for rep in representatives)

    return {
        "valid_directed_exchanges": total,
        "incidence_classes": len(signatures),
        "s3_representatives": len(representatives),
        "stabilizer_compressed_support_terms": stabilizer_term_count,
        "ah505_representative_support_terms": orbit_terms,
        "full_support_terms": full_terms,
        "additional_terms_removed_vs_ah505": orbit_terms - stabilizer_term_count,
        "support_reduction_vs_full_percent": round(
            100 * (full_terms - stabilizer_term_count) / full_terms, 6
        ),
        "exact_reconstruction": True,
        "full_json_bytes": len(full_raw),
        "ah505_json_bytes": len(orbit_raw),
        "ah506_json_bytes": len(stab_raw),
        "json_bytes_saved_vs_ah505": len(orbit_raw) - len(stab_raw),
        "json_savings_vs_ah505_percent": round(
            100 * (len(orbit_raw) - len(stab_raw)) / len(orbit_raw), 6
        ),
        "full_gzip_bytes": len(full_gz),
        "ah505_gzip_bytes": len(orbit_gz),
        "ah506_gzip_bytes": len(stab_gz),
        "gzip_bytes_saved_vs_ah505": len(orbit_gz) - len(stab_gz),
        "gzip_savings_vs_ah505_percent": round(
            100 * (len(orbit_gz) - len(stab_gz)) / len(orbit_gz), 6
        ),
        "accounting": "All payloads include format tags and complete reconstruction metadata; AH.506 also records each stabilizer subgroup. Deterministic compact JSON and gzip mtime=0.",
        "scope": "Lossless encoding of the finite auxiliary spanning-tree exchange census; not a knot/link invariant or a universal compression theorem.",
    }


if __name__ == "__main__":
    print(json.dumps(encode_and_verify(), sort_keys=True))
