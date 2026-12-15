#!/usr/bin/env python3
"""Partition ideal vertices into cusp components and audit each cusp link.

This separates the three ideal-vertex classes instead of pooling local labels
1, 2, and 3.  It also locates the already marked peripheral cycles mu_s and
lambda_s in the resulting cusp classes.  No Wirtinger index is assigned.
"""
from collections import defaultdict, deque
import json
from pathlib import Path

import borromean_strand_cusp_link as link
import borromean_strand_cusp_edge_orbits as peripheral
import borromean_mark_cusp_components as marked_cusps


class DSU:
    def __init__(self, items):
        self.parent = {x: x for x in items}

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.parent[b] = a


def main():
    entries, maps = {}, {}
    for tet, row in enumerate(link.ROWS):
        for face, raw in zip(link.FACES, row):
            entries[(tet, face)] = link.parse(raw)
            maps[(tet, face)] = link.full_map(face, entries[(tet, face)][1])

    ideal_vertices = [(t, v) for t in range(8) for v in range(4)]
    cusp_dsu = DSU(ideal_vertices)
    for (tet, face), (target, _image) in entries.items():
        mapping = maps[(tet, face)]
        for v in map(int, face):
            cusp_dsu.union((tet, v), (target, mapping[v]))

    cusp_groups = defaultdict(list)
    for occurrence in ideal_vertices:
        cusp_groups[cusp_dsu.find(occurrence)].append(occurrence)
    cusps = sorted((sorted(g) for g in cusp_groups.values()), key=lambda g: g[0])
    assert len(cusps) == 3, (len(cusps), cusps)
    cusp_id = {occ: i for i, group in enumerate(cusps, 1) for occ in group}

    # Build each link independently using endpoint incidences (t,v,w).
    records = []
    for cid, group in enumerate(cusps, 1):
        triangles = set(group)
        corners = [(t, v, w) for t, v in group for w in range(4) if w != v]
        corner_dsu = DSU(corners)
        sides = [(t, v, w) for t, v in group for w in range(4) if w != v]
        side_dsu = DSU(sides)

        for (tet, face), (target, _image) in entries.items():
            mapping = maps[(tet, face)]
            for v in map(int, face):
                v_image = mapping[v]
                if (tet, v) not in triangles:
                    continue
                for w in map(int, face):
                    if w == v:
                        continue
                    corner_dsu.union((tet, v, w), (target, v_image, mapping[w]))
            # A side of link triangle (tet,v) is opposite w and crosses the
            # original face opposite w. Pair it only when v lies in that face.
            w = next((x for x in range(4) if str(x) not in face), None)
            if w is not None:
                continue
            # For each v in this face, the link side opposite w is not in this
            # face; side pairings are handled below by the unique face opposite w.

        for (tet, v) in group:
            for w in range(4):
                if w == v:
                    continue
                face = "".join(str(x) for x in range(4) if x != w)
                target, _ = entries[(tet, face)]
                mapping = maps[(tet, face)]
                v_image, w_image = mapping[v], mapping[w]
                side_dsu.union((tet, v, w), (target, v_image, w_image))

        corner_groups = defaultdict(list)
        for corner in corners:
            corner_groups[corner_dsu.find(corner)].append(corner)
        side_groups = defaultdict(list)
        for side in sides:
            side_groups[side_dsu.find(side)].append(side)

        adjacency = defaultdict(set)
        valence = defaultdict(int)
        for orbit in side_groups.values():
            assert len(orbit) == 2, ("side orbit size", cid, orbit)
            t, v, w = orbit[0]
            endpoints = [
                corner_dsu.find((t, v, z))
                for z in range(4) if z not in (v, w)
            ]
            t2, v2, w2 = orbit[1]
            endpoints2 = [
                corner_dsu.find((t2, v2, z))
                for z in range(4) if z not in (v2, w2)
            ]
            assert set(endpoints) == set(endpoints2)
            a, b = endpoints
            adjacency[a].add(b)
            adjacency[b].add(a)
            valence[a] += 1
            valence[b] += 1

        seen, stack = set(), [next(iter(corner_groups))]
        while stack:
            x = stack.pop()
            if x not in seen:
                seen.add(x)
                stack.extend(adjacency[x] - seen)
        assert len(seen) == len(corner_groups), ("link disconnected", cid)

        chi = len(corner_groups) - len(side_groups) + len(triangles)
        assert chi == 0, ("link Euler characteristic", cid, chi)
        degenerate_triangles = sum(
            len({corner_dsu.find((t, v, w)) for w in range(4) if w != v}) < 3
            for t, v in group
        )

        records.append({
            "cusp_id": cid,
            "ideal_vertex_occurrences": [list(x) for x in group],
            "triangles": len(triangles),
            "link_vertices": len(corner_groups),
            "link_edges": len(side_groups),
            "link_euler_characteristic": chi,
            "link_connected": True,
            "degenerate_2_cell_boundaries": degenerate_triangles,
            "vertex_valences": sorted(valence.values()),
        })

    # Verify both peripheral cycles belong to one and the same ideal cusp.
    mu_triangle_cusps = {
        cusp_id[side[0]]
        for side in [((3, 1), 3), ((1, 1), 2)]
    }
    lambda_triangle_cusps = {
        cusp_id[side[0]]
        for side in [((3, 1), 2), ((2, 1), 3), ((2, 2), 3), ((3, 3), 2)]
    }
    assert len(mu_triangle_cusps) == 1, mu_triangle_cusps
    assert len(lambda_triangle_cusps) == 1, lambda_triangle_cusps
    assert mu_triangle_cusps == lambda_triangle_cusps
    selected = next(iter(mu_triangle_cusps))
    expected_strand = next(
        group for group in marked_cusps.cusp_triangle_components()
        if len(group) == 24
    )
    assert tuple(cusps[selected - 1]) == expected_strand
    assert expected_strand == tuple(
        (tet, vertex) for tet in range(8) for vertex in (1, 2, 3)
    )

    payload = {
        "status": "three_ideal_cusps_separated_and_audited",
        "cusps": records,
        "selected_peripheral_cusp_id": selected,
        "selected_peripheral_cusp_type": "knot_strand",
        "mu_lambda_same_cusp": True,
        "mu_chain": peripheral.mu,
        "lambda_chain": peripheral.lam,
        "wirtinger_component_index": "NOT_CERTIFIED",
        "reason": "The ideal triangulation determines cusp classes and peripheral cycles, but the ambient path from this cusp to the diagrammatic Wirtinger basepoint and named component arcs has not been certified.",
    }
    output = Path("certificados/borromean_ideal_cusp_classes.json")
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print("Ideal vertex classes:", len(cusps), "— PASS")
    for row in records:
        print(
            f"Cusp {row['cusp_id']}: triangles={row['triangles']}, "
            f"link V/E/F={row['link_vertices']}/{row['link_edges']}/{row['triangles']}, "
            f"chi={row['link_euler_characteristic']}, "
            f"degenerate_faces={row['degenerate_2_cell_boundaries']}, connected=PASS"
        )
    print("mu_s and lambda_s lie on the same cusp:", selected, "— PASS")
    print("Selected cusp equals the 24-triangle knot-strand class: PASS")
    print("Diagrammatic Wirtinger component index: OPEN (not inferred)")
    print("Certificate:", output)


if __name__ == "__main__":
    main()
