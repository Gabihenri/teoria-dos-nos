#!/usr/bin/env python3
"""AH.7.626-C15: reconstruct local quotient germ multisets from enriched endpoint records."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
inc = runpy.run_path(str(ROOT / "verificadores/ah7611_c15_component_endpoint_incidence.py"))
germ = runpy.run_path(str(ROOT / "verificadores/ah7613_c15_local_germ_orientation.py"))
MODELS = inc["MODELS"]
edges_fn = inc["edges_fn"]
torus = inc["torus"]
sub = germ["sub"]
germ_class = germ["germ_class"]


def enriched_endpoint_records(H):
    rows = []
    for edge_id, (p, q) in enumerate(edges_fn(H)):
        direction = sub(q, p)
        assert any(direction)
        rows.append((edge_id, 0, torus(p), direction))
        rows.append((edge_id, 1, torus(q), tuple(-x for x in direction)))
    return rows


def grouped_germs(rows):
    by_vertex = defaultdict(list)
    for edge_id, slot, vertex, inward in rows:
        by_vertex[vertex].append((edge_id, slot, inward))
    return by_vertex


def pair_signature(by_vertex):
    result = Counter()
    per_vertex = {}
    for vertex, germs in by_vertex.items():
        slots = [(edge, slot) for edge, slot, _ in germs]
        assert len(slots) == len(set(slots)), ("duplicate endpoint slot", vertex, slots)
        local = Counter()
        for first, second in combinations(germs, 2):
            kind = germ_class(first[2], second[2])
            local[kind] += 1
            result[kind] += 1
        per_vertex[vertex] = tuple(sorted(local.items()))
    return result, per_vertex


def main():
    total_models = total_records = total_vertices = 0
    for name, (H, a) in MODELS.items():
        # Independent baseline from AH.613's direct endpoint-germ construction.
        baseline = germ["vertex_germs"](H)
        baseline_counts, baseline_local = pair_signature(baseline)

        # Reconstruct the same local data from enriched endpoint records.
        rows = enriched_endpoint_records(H)
        recovered = grouped_germs(rows)
        recovered_counts, recovered_local = pair_signature(recovered)

        assert recovered_counts == baseline_counts, (
            name, "global local-germ pair classification changed", baseline_counts, recovered_counts
        )
        assert recovered_local == baseline_local, (
            name, "vertexwise local-germ signature changed"
        )
        assert len(rows) == 2 * len(edges_fn(H))
        total_models += 1
        total_records += len(rows)
        total_vertices += len(recovered)
        print(f"{name}: {len(edges_fn(H))} edges; {len(rows)} enriched endpoint germs; {len(recovered)} quotient vertices; local pair signatures reproduced.")
    print(f"PASS: {total_models} models; {total_records} endpoint-germ records; {total_vertices} quotient vertex classes.")
    print("PASS: vertexwise counts of opposite-ray, same-ray, and non-collinear germ pairs are exactly reconstructed from enriched endpoint records.")
    print("Scope: local germ reconstruction for the finite AH.583 edge enumeration only; no claim of complete vertex links, embedded graph neighborhoods, or global CW/link topology.")


if __name__ == "__main__":
    main()
