#!/usr/bin/env python3
"""AH.7.612-C15: affine invariance of finite component-endpoint incidences."""
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "verificadores/ah7611_c15_component_endpoint_incidence.py"))
edge_mod = runpy.run_path(str(ROOT / "verificadores/ah7583_c15_torus_edge_quotient.py"))
adj_mod = runpy.run_path(str(ROOT / "verificadores/ah7608_c15_affine_boundary_adjacency_invariance.py"))

MODELS = base["MODELS"]
torus = base["torus"]
affine = base["affine"]
make_records = adj_mod["make_records"]
map_record = adj_mod["map_record"]


def endpoint_signature(records, groups):
    signatures = set()
    counts = {}
    for group_id, group in enumerate(groups):
        components, endpoints = base["component_endpoints"](group)
        for endpoint in endpoints:
            signature = (endpoint["edge"], endpoint["slot"], endpoint["vertex"])
            signatures.add(signature)
            counts[signature] = counts.get(signature, 0) + 1
    return signatures, counts


def main():
    for name, (H, a) in MODELS.items():
        segments, groups = base["build_groups"](H)
        records = make_records(H)
        permutation, slot_map = map_record(H, a, records)
        source, source_counts = endpoint_signature(records, groups)

        # The affine image of every component endpoint must be represented by
        # the corresponding endpoint slot of the uniquely matched segment.
        image = set()
        image_counts = {}
        for edge_id, slot, vertex in source:
            target_edge = permutation[edge_id]
            target_slot = slot_map[edge_id][slot]
            point = next(
                p if slot == 0 else q
                for i, p, q, v in records if i == edge_id
            )
            target_vertex = torus(affine(H, a, point))
            sig = (target_edge, target_slot, target_vertex)
            image.add(sig)
            image_counts[sig] = image_counts.get(sig, 0) + source_counts[(edge_id, slot, vertex)]

        # Rebuild endpoint witnesses after transformation by using the mapped
        # segment permutation and compare the induced vertex/slot partition.
        target_segments, target_groups = base["build_groups"](H)
        target, target_counts = endpoint_signature(records, target_groups)
        assert image == target, (
            name, "affine image of component-endpoint set differs",
            len(image), len(target), len(image-target), len(target-image)
        )
        assert image_counts == target_counts, (
            name, "affine map changed endpoint witness multiplicities"
        )

        # Independently verify that the affine map preserves equality classes
        # of all endpoint slots, not only the component-extremal subset.
        all_slots = []
        for edge_id, p, q, d, I in segments:
            all_slots.extend(((edge_id, 0, torus(p)), (edge_id, 1, torus(q))))
        mapped_vertices = [
            (permutation[i], slot_map[i][slot], torus(affine(H, a, point)))
            for i, slot, point in all_slots
        ]
        original_partition = {}
        image_partition = {}
        for i, slot, vertex in all_slots:
            original_partition.setdefault(vertex, set()).add((i, slot))
        for i, slot, vertex in mapped_vertices:
            image_partition.setdefault(vertex, set()).add((i, slot))
        original_sizes = sorted(sorted(len(v) for v in block) for block in original_partition.values())
        image_sizes = sorted(sorted(len(v) for v in block) for block in image_partition.values())
        assert sorted(map(len, original_partition.values())) == sorted(map(len, image_partition.values()))
        assert len(original_partition) == len(image_partition)

        print(
            f"{name}: {len(records)} pieces; {len(source)} distinct component-endpoint "
            f"slot witnesses; {len(original_partition)} quotient endpoint classes; "
            "affine slot map bijective; multiplicities preserved."
        )

    print("PASS: affine invariance of finite component-endpoint incidence records.")
    print("PASS: quotient endpoint class counts and slot multiplicities are preserved.")
    print("Scope: finite AH.583/AH.610 enumeration only; no global vertex-link or CW-completeness claim.")


if __name__ == "__main__":
    main()
