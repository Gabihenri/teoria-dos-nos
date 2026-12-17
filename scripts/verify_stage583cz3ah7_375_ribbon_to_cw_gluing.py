#!/usr/bin/env python3
"""AH.7.375: integrate ribbon thickening output with CW boundary gluing.

The adapter converts the AH.7.373 disk-and-band presentation into the input
schema of AH.7.374. It reconstructs actual cyclic boundary subcomplexes,
orients each boundary edge along its cycle, and adjusts face-word signs when
an edge orientation is reversed. It then delegates the quotient to AH.7.374.
"""
import importlib.util
from pathlib import Path


def _load_sibling(filename, module_name):
    path = Path(__file__).resolve().parent / filename
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH373 = _load_sibling(
    "verify_stage583cz3ah7_373_polygonal_cw_presentation.py", "ah7373_adapter"
)
AH374 = _load_sibling(
    "verify_stage583cz3ah7_374_boundary_cw_gluing.py", "ah7374_adapter"
)


def ribbon_to_cw_complex(vertex_cycles, edge_pairs):
    """Build AH.7.373 and expose a complete oriented CW input for AH.7.374."""
    presentation = AH373.build_polygonal_cw(vertex_cycles, edge_pairs)
    edge_endpoints = {}
    faces = []

    for disk in presentation["vertex_disk_faces"]:
        corners = disk["corners"]
        word = disk["boundary_word"]
        for i in range(len(word) // 2):
            attachment_edge, _ = word[2 * i]
            free_edge, _ = word[2 * i + 1]
            edge_endpoints[attachment_edge] = (corners[2 * i], corners[2 * i + 1])
            edge_endpoints[free_edge] = (
                corners[2 * i + 1], corners[(2 * i + 2) % len(corners)]
            )
        faces.append(list(word))

    boundary_records = presentation["boundary"]["boundary_edges"]
    for record in boundary_records:
        edge_endpoints[record["cell"]] = (record["tail"], record["head"])

    # Reconstruct each boundary cycle from its actual endpoint graph.
    incidence = {}
    for record in boundary_records:
        incidence.setdefault(record["tail"], []).append(record["cell"])
        incidence.setdefault(record["head"], []).append(record["cell"])
    if any(len(edges) != 2 for edges in incidence.values()):
        raise AssertionError("AH.7.373 boundary is not a disjoint union of circles")

    record_by_id = {r["cell"]: r for r in boundary_records}
    unseen = set(record_by_id)
    boundary_components = []
    boundary_orientation = {}
    while unseen:
        first = min(unseen, key=repr)
        first_record = record_by_id[first]
        vertices = [first_record["tail"]]
        edges = []
        current_vertex = first_record["tail"]
        current_edge = first
        while True:
            if current_edge not in unseen:
                raise AssertionError("boundary traversal reused an edge")
            unseen.remove(current_edge)
            edges.append(current_edge)
            record = record_by_id[current_edge]
            tail, head = record["tail"], record["head"]
            if tail == current_vertex:
                next_vertex = head
            elif head == current_vertex:
                next_vertex = tail
            else:
                raise AssertionError("boundary edge is not incident to traversal vertex")
            boundary_orientation[current_edge] = (current_vertex, next_vertex)
            vertices.append(next_vertex)
            if next_vertex == vertices[0]:
                break
            candidates = [e for e in incidence[next_vertex] if e != current_edge]
            if len(candidates) != 1:
                raise AssertionError("boundary cycle continuation is ambiguous")
            current_vertex, current_edge = next_vertex, candidates[0]
        vertices.pop()  # closing vertex repeats the first
        boundary_components.append({"vertices": vertices, "edges": edges})

    # Reorient boundary 1-cells along their extracted cyclic order. A face
    # incidence changes sign exactly when its edge orientation is reversed.
    for edge, oriented_endpoints in boundary_orientation.items():
        old = edge_endpoints[edge]
        if old == oriented_endpoints:
            continue
        if old != oriented_endpoints[::-1]:
            raise AssertionError("boundary orientation is incompatible with edge endpoints")
        edge_endpoints[edge] = oriented_endpoints

    for disk in presentation["vertex_disk_faces"]:
        pass
    for face in presentation["band_faces"]:
        faces.append(list(face["boundary_word"]))

    # Rewrite all face words after boundary-edge orientation normalization.
    old_orientations = {
        r["cell"]: (r["tail"], r["head"]) for r in boundary_records
    }
    # Original disk and band words use the AH.7.373 edge orientation.
    # Flip only boundary incidences whose edge was reversed above.
    for word in faces:
        for index, (edge, sign) in enumerate(word):
            if edge in old_orientations:
                old = old_orientations[edge]
                new = edge_endpoints[edge]
                if old == new[::-1]:
                    word[index] = (edge, -sign)

    complex_data = {
        "vertices": list(presentation["cells"]["zero_cells"]),
        "edges": edge_endpoints,
        "faces": faces,
        "boundary_components": boundary_components,
    }
    # Internal consistency: every face word and boundary reference is present.
    if set(edge_endpoints) != set(presentation["cells"]["one_cells"]):
        raise AssertionError("adapter did not recover every 1-cell")
    return {"complex": complex_data, "source_presentation": presentation}


def compose_ribbon_presentations(
    left_ribbon, right_ribbon, boundary_pairs, offsets=None
):
    """Convert two ribbon maps and glue selected boundary circles."""
    left = ribbon_to_cw_complex(*left_ribbon)["complex"]
    right = ribbon_to_cw_complex(*right_ribbon)["complex"]
    quotient = AH374.glue_along_boundary_circles(
        left, right, boundary_pairs, offsets
    )
    return {
        "left": left,
        "right": right,
        "quotient": quotient,
        "pipeline": ["AH.7.373 ribbon-to-polygonal-CW", "AH.7.374 boundary-CW-gluing"],
    }


def verify():
    disk = ([("a",), ("b",)], [("a", "b")])
    left = ribbon_to_cw_complex(*disk)
    right = ribbon_to_cw_complex(*disk)
    assert len(left["complex"]["boundary_components"]) == 1
    assert len(left["complex"]["boundary_components"][0]["edges"]) == 4
    composed = compose_ribbon_presentations(disk, disk, [(0, 0)], [0])
    assert composed["quotient"]["quotient_counts"] == {
        "vertices": 4, "edges": 4, "faces": 2, "euler_characteristic": 2
    }
    return {
        "left_boundary_components": len(left["complex"]["boundary_components"]),
        "left_boundary_subdivision": len(left["complex"]["boundary_components"][0]["edges"]),
        "sphere_quotient": composed["quotient"]["quotient_counts"],
        "pipeline": composed["pipeline"],
        "scope": "integrated finite disk-and-band examples; equal boundary subdivisions required",
    }


if __name__ == "__main__":
    print(verify())
