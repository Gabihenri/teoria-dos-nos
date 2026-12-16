#!/usr/bin/env python3
"""Etapa 583-CW: minimal scalar fingerprints for the 26 exact component classes."""
# Input artifact path is the extracted JSON at the workflow inputs root.
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

EXPECTED_CV_ZIP_SHA256 = "bded0360491db7ff77e19c2c876be5bd0fdb748341e134167941d022088e6790"

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--artifact-json", type=Path, required=True)
    p.add_argument("--source-artifact-zip-sha256", required=True)
    p.add_argument("--output-dir", type=Path, required=True)
    a = p.parse_args()

    raw = a.artifact_json.read_bytes()
    json_sha = hashlib.sha256(raw).hexdigest()
    if a.source_artifact_zip_sha256 != EXPECTED_CV_ZIP_SHA256:
        raise ValueError("unexpected Stage 583-CV artifact digest")
    cv = json.loads(raw)
    reps = cv["class_representatives"]
    if len(reps) != 26 or cv["exact_classes_from_583cu"] != 26:
        raise ValueError("CV artifact does not contain 26 exact classes")
    if sum(x["class_multiplicity"] for x in reps) != 40709:
        raise ValueError("component multiplicities do not sum to 40,709")

    for x in reps:
        inv = x["invariants"]
        if sum(v for _, v in inv["column_degree_histogram"]) != x["column_vertices"]:
            raise ValueError("column histogram count mismatch")
        if sum(k*v for k, v in inv["column_degree_histogram"]) != x["edges"]:
            raise ValueError("column degree sum != edge count")
        if sum(v for _, v in inv["edge_label_histogram"]) != x["edges"]:
            raise ValueError("edge-label total mismatch")
        if sum(v for _, _, _, v in inv["degree_pair_label_histogram"]) != x["edges"]:
            raise ValueError("joint profile total mismatch")

    def collision_report(fn):
        groups = {}
        for x in reps:
            groups.setdefault(fn(x), []).append(x["component_id"])
        return {
            "distinct_signatures": len(groups),
            "collision_groups": [
                {"signature": list(k) if isinstance(k, tuple) else k, "component_ids": v}
                for k, v in groups.items() if len(v) > 1
            ],
        }

    reports = {
        "column_vertex_count": collision_report(lambda x: x["column_vertices"]),
        "row_vertex_count": collision_report(lambda x: x["row_vertices"]),
        "edge_count": collision_report(lambda x: x["edges"]),
        "column_count_plus_edge_count": collision_report(lambda x: (x["column_vertices"], x["edges"])),
        "row_count_plus_edge_count": collision_report(lambda x: (x["row_vertices"], x["edges"])),
        "total_vertex_count_plus_edge_count": collision_report(lambda x: (x["row_vertices"] + x["column_vertices"], x["edges"])),
        "column_degree_moments_0_through_1": collision_report(lambda x: (x["column_vertices"], x["edges"])),
    }
    if reports["column_vertex_count"]["distinct_signatures"] != 25:
        raise ValueError("unexpected column-count collision profile")
    if reports["edge_count"]["distinct_signatures"] != 25:
        raise ValueError("unexpected edge-count collision profile")
    if reports["column_count_plus_edge_count"]["distinct_signatures"] != 26:
        raise ValueError("column-count/edge-count pair failed to separate all classes")
    if reports["row_count_plus_edge_count"]["distinct_signatures"] != 25:
        raise ValueError("unexpected row-count/edge-count profile")
    if reports["total_vertex_count_plus_edge_count"]["distinct_signatures"] != 26:
        raise ValueError("total-vertex/edge pair failed to separate all classes")

    result = {
        "stage": "583-CW-minimal-scalar-fingerprint-26-exact-classes",
        "status": "passed",
        "source_stage": "583-CV",
        "source_artifact_zip_sha256": a.source_artifact_zip_sha256,
        "source_artifact_json_sha256": json_sha,
        "source_input_sha256": cv["source_input_sha256"],
        "equations_compressed_sha256": cv["equations_compressed_sha256"],
        "field": "F5",
        "exact_class_count": 26,
        "nontrivial_component_count": cv["nontrivial_component_count"],
        "component_multiplicity_sum": sum(x["class_multiplicity"] for x in reps),
        "minimal_degree_moment_prefix": {
            "moment_0": "number of column vertices",
            "moment_1": "sum of column degrees = number of edges",
            "distinct_signatures": 26,
        },
        "reports": reports,
        "class_signatures": [
            {
                "representative_component_id": x["component_id"],
                "multiplicity": x["class_multiplicity"],
                "row_vertices": x["row_vertices"],
                "column_vertices": x["column_vertices"],
                "edges": x["edges"],
            }
            for x in reps
        ],
        "conclusion": "The pair (number of column vertices, number of edges) distinguishes all 26 exact isomorphism classes. Each coordinate alone distinguishes only 25 classes. The pair is the degree-moment prefix (m0,m1) of the column-side degree histogram.",
        "scope_limit": "This is a finite classification result for the 26 exact classes in the audited F5 incidence graph. It is not a universal graph-isomorphism criterion.",
    }
    a.output_dir.mkdir(parents=True, exist_ok=True)
    (a.output_dir / "borromean_stage583cw_minimal_scalar_fingerprint_f5.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n"
    )
    print(json.dumps({k: v for k, v in result.items() if k != "class_signatures"}, sort_keys=True))

if __name__ == "__main__":
    main()
