#!/usr/bin/env python3
"""AH.7.494: compare actual JSON/CSV and gzip payloads for three encodings."""
import csv
import gzip
import importlib.util
import io
import json
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7488", HERE / "verify_stage583cz3ah7_488_structural_boundary_swap.py"
)
AH488 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH488)
AH472, AH456 = AH488.AH472, AH488.AH456


def build_histograms():
    vertices, weights, _, _ = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    edges = set(weights)
    joint = defaultdict(Counter)
    total = 0
    for record in records:
        tree = {tuple(edge) for edge in record["tree"]}
        for retained in sorted(tree):
            for removed in sorted(tree - {retained}):
                u_side, w_side, b_side = AH488.partition_for(vertices, tree, retained, removed)
                for inserted in sorted(edges - tree):
                    if not (((inserted[0] in w_side and inserted[1] in b_side)
                             or (inserted[1] in w_side and inserted[0] in b_side))):
                        continue
                    cut = AH472._components(vertices, tree, {removed})
                    if not any(AH472._crosses(inserted, side) for side in cut):
                        continue
                    x = AH488.between_count(edges, w_side, b_side)
                    y = AH488.between_count(edges, u_side, w_side)
                    sig = (
                        len(set(retained) & set(removed)),
                        len(set(retained) & set(inserted)),
                        len(set(removed) & set(inserted)),
                        len(set(retained) | set(removed) | set(inserted)),
                    )
                    joint[sig][(x, y)] += 1
                    total += 1
    if total != 828696 or len(joint) != 8:
        raise AssertionError("AH.494 source census mismatch")
    return joint, total


def compact_json_bytes(obj):
    return json.dumps(obj, separators=(",", ":"), sort_keys=True).encode("utf-8")


def csv_bytes(rows):
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")


def verify():
    joint, total = build_histograms()
    base = 10
    bivar_classes, laurent_classes, radix_classes = [], [], []
    bivar_rows, laurent_rows, radix_rows = [], [], []
    bivar_support = laurent_support = radix_support = 0

    for sig in sorted(joint):
        hist = joint[sig]
        bterms = [[x, y, c] for (x, y), c in sorted(hist.items())]
        lhist, rhist = Counter(), Counter()
        for (x, y), c in hist.items():
            lhist[x-y] += c
            rhist[x+base*y] += c
        lterms = [[d, c] for d, c in sorted(lhist.items())]
        rterms = [[n, c] for n, c in sorted(rhist.items())]
        bivar_classes.append({"s": list(sig), "t": bterms})
        laurent_classes.append({"s": list(sig), "t": lterms})
        radix_classes.append({"s": list(sig), "t": rterms})
        bivar_support += len(bterms)
        laurent_support += len(lterms)
        radix_support += len(rterms)
        for x, y, c in bterms:
            bivar_rows.append([*sig, x, y, c])
        for d, c in lterms:
            laurent_rows.append([*sig, d, c])
        for n, c in rterms:
            radix_rows.append([*sig, n, c])

        reconstructed_b = Counter({(x, y): c for x, y, c in bterms})
        if reconstructed_b != hist:
            raise AssertionError("Bivariate reconstruction mismatch")
        reconstructed_l = Counter()
        for (x, y), c in hist.items():
            reconstructed_l[x-y] += c
        if reconstructed_l != lhist:
            raise AssertionError("Laurent projection mismatch")
        reconstructed_r = Counter()
        for (x, y), c in hist.items():
            n = x + base*y
            if (n % base, n // base) != (x, y):
                raise AssertionError("Radix decode mismatch")
            reconstructed_r[n] += c
        if reconstructed_r != rhist:
            raise AssertionError("Radix reconstruction mismatch")

    objects = {
        "bivariate": {"v": 1, "classes": bivar_classes},
        "laurent": {"v": 1, "classes": laurent_classes},
        "radix": {"v": 1, "base": base, "classes": radix_classes},
    }
    raw = {k: compact_json_bytes(v) for k, v in objects.items()}
    compressed = {k: gzip.compress(v, mtime=0) for k, v in raw.items()}
    csvs = {
        "bivariate": csv_bytes([["a","b","c","u","x","y","multiplicity"]] + bivar_rows),
        "laurent": csv_bytes([["a","b","c","u","difference","multiplicity"]] + laurent_rows),
        "radix": csv_bytes([["a","b","c","u","exponent","multiplicity"]] + radix_rows),
    }
    csv_gz = {k: gzip.compress(v, mtime=0) for k, v in csvs.items()}
    if bivar_support != 348 or radix_support != 348 or total != 828696:
        raise AssertionError("Support or total multiplicity changed")
    return {
        "valid_directed_exchanges": total,
        "classes": len(joint),
        "support_terms": {"bivariate": bivar_support, "laurent": laurent_support, "radix": radix_support},
        "payload_bytes": {k: len(v) for k, v in raw.items()},
        "gzip_payload_bytes": {k: len(v) for k, v in compressed.items()},
        "csv_bytes": {k: len(v) for k, v in csvs.items()},
        "csv_gzip_bytes": {k: len(v) for k, v in csv_gz.items()},
        "json_savings_vs_bivariate_bytes": {k: len(raw["bivariate"])-len(raw[k]) for k in raw},
        "gzip_savings_vs_bivariate_bytes": {k: len(compressed["bivariate"])-len(compressed[k]) for k in compressed},
        "csv_savings_vs_bivariate_bytes": {k: len(csvs["bivariate"])-len(csvs[k]) for k in csvs},
        "csv_gzip_savings_vs_bivariate_bytes": {k: len(csv_gz["bivariate"])-len(csv_gz[k]) for k in csv_gz},
        "encoding_validation": "All representations reconstructed their source histograms; radix decoded exactly; Laurent retained the projected difference histogram.",
        "scope": "Byte counts for these exact compact JSON and CSV schemas, plus deterministic gzip of each. Not a universal storage benchmark.",
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
