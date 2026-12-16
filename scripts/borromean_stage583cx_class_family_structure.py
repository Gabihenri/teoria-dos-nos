#!/usr/bin/env python3
"""Etapa 583-CX: class families by multiplicity, size, density and cycle rank."""
import argparse
import hashlib
import json
import zipfile
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

EXPECTED_CW_ZIP_SHA256 = "e06b7151c29bb468d766c9eff29b25545c3f5d81352faddc4f65c37892468d3e"

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--artifact-zip", type=Path, required=True)
    p.add_argument("--output-dir", type=Path, required=True)
    a = p.parse_args()
    raw_zip = a.artifact_zip.read_bytes()
    zip_sha = hashlib.sha256(raw_zip).hexdigest()
    if zip_sha != EXPECTED_CW_ZIP_SHA256:
        raise ValueError("unexpected 583-CW artifact digest")
    with zipfile.ZipFile(a.artifact_zip) as z:
        names = [n for n in z.namelist() if n.endswith(".json")]
        if len(names) != 1:
            raise ValueError(f"expected one JSON file, found {names}")
        raw = z.read(names[0])
    source_json_sha = hashlib.sha256(raw).hexdigest()
    cw = json.loads(raw)
    if cw["exact_class_count"] != 26 or cw["nontrivial_component_count"] != 40709:
        raise ValueError("unexpected upstream class/component counts")
    classes = cw["class_signatures"]
    if len(classes) != 26 or sum(x["multiplicity"] for x in classes) != 40709:
        raise ValueError("class representatives/multiplicities inconsistent")

    rows_total = cols_total = edges_total = vertices_total = 0
    mult_groups = defaultdict(list)
    topology = defaultdict(lambda: {"class_count": 0, "component_count": 0, "edges_total": 0})
    profiles = []
    for x in classes:
        r, c, e, m = (int(x[k]) for k in ("row_vertices", "column_vertices", "edges", "multiplicity"))
        n = r + c
        beta = e - n + 1  # connected component cyclomatic number
        if beta < 0:
            raise ValueError("negative cyclomatic number for a connected component")
        kind = "tree" if beta == 0 else ("unicyclic" if beta == 1 else "multicyclic")
        rows_total += r*m
        cols_total += c*m
        edges_total += e*m
        vertices_total += n*m
        mult_groups[m].append(x)
        topology[kind]["class_count"] += 1
        topology[kind]["component_count"] += m
        topology[kind]["edges_total"] += e*m
        profiles.append({
            "representative_component_id": x["representative_component_id"],
            "multiplicity": m,
            "row_vertices": r,
            "column_vertices": c,
            "vertices": n,
            "edges": e,
            "cycle_rank_beta": beta,
            "topology": kind,
            "edge_vertex_ratio": {"numerator": e, "denominator": n},
            "mean_degree": {"numerator": 2*e, "denominator": n},
            "side_imbalance_row_minus_column": r-c,
            "components_weighted_vertices": n*m,
            "components_weighted_edges": e*m
        })

    multiplicity_summary = []
    for m, group in sorted(mult_groups.items()):
        multiplicity_summary.append({
            "per_class_multiplicity": m,
            "number_of_exact_classes": len(group),
            "components_in_family": m*len(group),
            "edges_per_component_sum_weighted": sum(x["edges"] for x in group)*m,
            "vertices_per_component_sum_weighted": sum(x["row_vertices"]+x["column_vertices"] for x in group)*m,
            "representative_ids": [x["representative_component_id"] for x in group]
        })

    assert rows_total == 1026774
    assert cols_total == 787326
    assert edges_total == 2984225
    assert vertices_total == 1814100
    assert sum(v["component_count"] for v in topology.values()) == 40709
    assert topology["tree"]["component_count"] == 19800
    assert topology["unicyclic"]["component_count"] == 1505
    assert topology["multicyclic"]["component_count"] == 19404
    giant = [x for x in classes if x["multiplicity"] == 1]
    giant_edges = sum(x["edges"] for x in giant)
    giant_vertices = sum(x["row_vertices"]+x["column_vertices"] for x in giant)
    result = {
        "stage": "583-CX-exact-class-family-structure",
        "status": "passed",
        "source_stage": "583-CW",
        "source_artifact_zip_sha256": zip_sha,
        "source_artifact_json_sha256": source_json_sha,
        "source_input_sha256": cw["source_input_sha256"],
        "equations_compressed_sha256": cw["equations_compressed_sha256"],
        "field": "F5",
        "exact_class_count": 26,
        "nontrivial_component_count": 40709,
        "weighted_global_totals": {
            "row_vertices": rows_total,
            "column_vertices": cols_total,
            "vertices": vertices_total,
            "edges": edges_total
        },
        "multiplicity_families": multiplicity_summary,
        "topology_by_cycle_rank": {
            k: v for k, v in sorted(topology.items())
        },
        "multiplicity_one_four_large_components": {
            "class_count": len(giant),
            "component_count": len(giant),
            "vertices_total": giant_vertices,
            "edges_total": giant_edges,
            "component_share": {"numerator": len(giant), "denominator": 40709},
            "vertex_share": {"numerator": giant_vertices, "denominator": vertices_total},
            "edge_share": {"numerator": giant_edges, "denominator": edges_total},
            "edge_share_decimal": float(Fraction(giant_edges, edges_total))
        },
        "class_profiles": profiles,
        "interpretation": {
            "trees": "The four tree classes account for 19,800 components.",
            "unicyclic": "One exact class accounts for 1,505 unicyclic components.",
            "multicyclic": "The remaining 21 exact classes account for 19,404 multicyclic components.",
            "large_components": "Four multiplicity-one classes contain only four components but a substantial share of all vertices and edges."
        },
        "scope_limit": "Exact structural census of the 26 already certified incidence-graph isomorphism classes over F5. Cycle rank is a graph invariant; this census does not establish matrix equivalence, nonlinear conjugacy, or geometric equivalence."
    }
    a.output_dir.mkdir(parents=True, exist_ok=True)
    out = a.output_dir / "borromean_stage583cx_class_family_structure_f5.json"
    out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({k:v for k,v in result.items() if k != "class_profiles"}, sort_keys=True))

if __name__ == "__main__":
    main()
