#!/usr/bin/env python3
"""AH.7.625-C15: reconstruct finite quotient endpoint incidences from enriched edge records."""
from collections import Counter, defaultdict
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
inc = runpy.run_path(str(ROOT / "verificadores/ah7611_c15_component_endpoint_incidence.py"))
MODELS = inc["MODELS"]
build_groups = inc["build_groups"]
all_endpoint_incidence = inc["all_endpoint_incidence"]
torus = inc["torus"]


def enriched_edge_records(segments):
    # Retain original edge identity, ordered endpoints, canonical direction,
    # and the endpoint slot (0 for p, 1 for q).
    rows = []
    for edge_id, p, q, d, I in segments:
        rows.append((edge_id, 0, p, d))
        rows.append((edge_id, 1, q, d))
    return rows


def reconstruct_endpoint_classes(rows):
    result = defaultdict(list)
    for edge_id, slot, point, direction in rows:
        result[torus(point)].append((edge_id, slot, point, direction))
    return result


def normalized(classes):
    return {
        vertex: sorted((edge, slot) for edge, slot, _, _ in records)
        for vertex, records in classes.items()
    }


def main():
    total_models = total_edges = total_endpoint_records = total_vertex_classes = 0
    for name, (H, a) in MODELS.items():
        segments, groups = build_groups(H)
        expected = all_endpoint_incidence(segments)
        rows = enriched_edge_records(segments)
        recovered = reconstruct_endpoint_classes(rows)
        expected_norm = {
            vertex: sorted((edge, slot) for edge, slot, _, _ in records)
            for vertex, records in expected.items()
        }
        recovered_norm = normalized(recovered)
        assert recovered_norm == expected_norm, (
            name, "reconstructed quotient endpoint incidences differ from source incidence"
        )
        # Every endpoint record is retained, including both slots of loop edges.
        assert sum(map(len, recovered.values())) == 2 * len(segments)
        loop_slots = 0
        for edge_id, p, q, d, I in segments:
            if torus(p) == torus(q):
                slots = {(edge, slot) for edge, slot, _, _ in recovered[torus(p)]
                         if edge == edge_id}
                assert slots == {(edge_id, 0), (edge_id, 1)}, (
                    name, edge_id, "loop endpoint slots collapsed", slots
                )
                loop_slots += 2
        total_models += 1
        total_edges += len(segments)
        total_endpoint_records += len(rows)
        total_vertex_classes += len(recovered)
        print(f"{name}: {len(segments)} edges; {len(rows)} endpoint-slot records; {len(recovered)} quotient vertex classes; {loop_slots} loop-slot records retained.")
    print(f"PASS: {total_models} models; {total_edges} edges; {total_endpoint_records} endpoint-slot records; {total_vertex_classes} quotient vertex classes.")
    print("PASS: enriched records recover the finite quotient endpoint-incidence multiset exactly, preserving edge identity and endpoint slots.")
    print("Scope: reconstruction for the finite AH.583 edge enumeration; no proof of global edge-set completeness, full vertex links, or CW attaching-map completeness.")


if __name__ == "__main__":
    main()
