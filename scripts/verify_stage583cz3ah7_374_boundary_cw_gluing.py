#!/usr/bin/env python3
"""AH.7.374: finite CW gluing along paired boundary circle subcomplexes.

Two finite 2D CW presentations are glued along selected boundary components.
Each component is an oriented cyclic list (vertices, edges), with edge i
running vertex i to vertex i+1. The gluing map reverses orientation:
left vertex i -> right vertex (offset-i) mod n, and left edge i ->
right edge (offset-i-1) mod n with reversed edge orientation.

Only boundary 0- and 1-cells are identified; 2-cells and interior cells remain
distinct. The result is a quotient CW presentation, not necessarily regular.
"""


class UnionFind:
    def __init__(self):
        self.parent = {}

    def add(self, x):
        self.parent.setdefault(x, x)

    def find(self, x):
        self.add(x)
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[rb] = ra


def _validate_complex(complex_data, label):
    vertices = list(complex_data["vertices"])
    edges = complex_data["edges"]
    faces = complex_data["faces"]
    if len(vertices) != len(set(vertices)):
        raise ValueError(f"{label}: duplicate vertex identifiers")
    if len(edges) != len(set(edges)):
        raise ValueError(f"{label}: duplicate edge identifiers")
    V = set(vertices)
    for eid, endpoints in edges.items():
        if len(endpoints) != 2 or endpoints[0] not in V or endpoints[1] not in V:
            raise ValueError(f"{label}: edge has invalid endpoints")
    for face in faces:
        for eid, sign in face:
            if eid not in edges or sign not in (-1, 1):
                raise ValueError(f"{label}: invalid face attaching word")
    return V, edges, faces


def _validate_boundary_components(components, vertices, edges, label):
    used_v, used_e = set(), set()
    for ci, comp in enumerate(components):
        vs, es = comp["vertices"], comp["edges"]
        if len(vs) < 2 or len(vs) != len(es):
            raise ValueError(f"{label}: boundary component must have equal nontrivial vertex/edge cycles")
        if len(vs) != len(set(vs)) or len(es) != len(set(es)):
            raise ValueError(f"{label}: boundary component repeats a cell")
        if any(v not in vertices for v in vs) or any(e not in edges for e in es):
            raise ValueError(f"{label}: boundary references unknown cells")
        if used_v.intersection(vs) or used_e.intersection(es):
            raise ValueError(f"{label}: distinct boundary components must be cell-disjoint")
        used_v.update(vs)
        used_e.update(es)
        for i, eid in enumerate(es):
            tail, head = edges[eid]
            if (tail, head) != (vs[i], vs[(i + 1) % len(vs)]):
                raise ValueError(f"{label}: boundary edge orientation/endpoints disagree")
    return used_v, used_e


def glue_along_boundary_circles(left, right, boundary_pairs, offsets=None):
    """Glue selected boundary components by orientation-reversing PL maps.

    boundary_pairs is a list of (left_component_index, right_component_index).
    offsets is a parallel list of cyclic offsets; omitted offsets default to 0.
    """
    LV, LE, LF = _validate_complex(left, "left")
    RV, RE, RF = _validate_complex(right, "right")
    lbc, rbc = left["boundary_components"], right["boundary_components"]
    _validate_boundary_components(lbc, LV, LE, "left")
    _validate_boundary_components(rbc, RV, RE, "right")
    if not boundary_pairs:
        raise ValueError("at least one boundary-component pair is required")
    if offsets is None:
        offsets = [0] * len(boundary_pairs)
    if len(offsets) != len(boundary_pairs):
        raise ValueError("one offset is required per boundary pair")

    used_l, used_r = set(), set()
    vertex_uf, edge_uf = UnionFind(), UnionFind()
    for v in LV:
        vertex_uf.add(("L", v))
    for v in RV:
        vertex_uf.add(("R", v))
    for e in LE:
        edge_uf.add(("L", e))
    for e in RE:
        edge_uf.add(("R", e))

    edge_orientation = {}
    for e, (u, v) in LE.items():
        edge_orientation[("L", e)] = (("L", u), ("L", v))
    for e, (u, v) in RE.items():
        edge_orientation[("R", e)] = (("R", u), ("R", v))

    for pair_index, ((li, ri), offset) in enumerate(zip(boundary_pairs, offsets)):
        if not (0 <= li < len(lbc) and 0 <= ri < len(rbc)):
            raise ValueError("boundary component index out of range")
        if li in used_l or ri in used_r:
            raise ValueError("a boundary component cannot be paired more than once")
        used_l.add(li)
        used_r.add(ri)
        lc, rc = lbc[li], rbc[ri]
        n = len(lc["edges"])
        if n != len(rc["edges"]):
            raise ValueError("paired boundary components must have equal subdivisions")
        if not isinstance(offset, int) or not (0 <= offset < n):
            raise ValueError("offset must be an integer in the cyclic range")

        for i in range(n):
            jv = (offset - i) % n
            je = (offset - i - 1) % n
            lv, rv = ("L", lc["vertices"][i]), ("R", rc["vertices"][jv])
            le, re = ("L", lc["edges"][i]), ("R", rc["edges"][je])
            vertex_uf.union(lv, rv)
            edge_uf.union(le, re)

    # Every quotient edge must have endpoints equal to the quotient endpoints
    # of its representative; boundary identifications are orientation-reversing.
    edge_classes = {}
    for tagged_edge in list(edge_orientation):
        root = edge_uf.find(tagged_edge)
        edge_classes.setdefault(root, []).append(tagged_edge)
    quotient_edge_endpoints = {}
    for root, members in edge_classes.items():
        canonical = members[0]
        tail, head = edge_orientation[canonical]
        quotient_edge_endpoints[root] = (vertex_uf.find(tail), vertex_uf.find(head))
        for member in members[1:]:
            mt, mh = edge_orientation[member]
            endpoints = (vertex_uf.find(mt), vertex_uf.find(mh))
            if endpoints == quotient_edge_endpoints[root]:
                continue
            if endpoints == quotient_edge_endpoints[root][::-1]:
                continue
            raise AssertionError("identified edges have incompatible quotient endpoints")

    # Preserve each 2-cell; rewrite its attaching word to quotient edge classes.
    quotient_faces = []
    for side, faces, edge_map in (("L", LF, LE), ("R", RF, RE)):
        for face_index, word in enumerate(faces):
            rewritten = []
            for eid, sign in word:
                tagged = (side, eid)
                root = edge_uf.find(tagged)
                canonical = edge_classes[root][0]
                tagged_ends = tuple(vertex_uf.find(x) for x in edge_orientation[tagged])
                canonical_ends = tuple(vertex_uf.find(x) for x in edge_orientation[canonical])
                same_orientation = tagged_ends == canonical_ends
                reverse_orientation = tagged_ends == canonical_ends[::-1]
                if not same_orientation and not reverse_orientation:
                    raise AssertionError("cannot orient quotient face edge")
                rewritten.append((root, sign if same_orientation else -sign))
            quotient_faces.append({
                "source": (side, face_index),
                "boundary_word": rewritten,
            })

    quotient_vertices = {vertex_uf.find(("L", v)) for v in LV}
    quotient_vertices.update(vertex_uf.find(("R", v)) for v in RV)
    quotient_edges = set(edge_classes)
    Vq, Eq, Fq = len(quotient_vertices), len(quotient_edges), len(quotient_faces)
    chi_left = len(LV) - len(LE) + len(LF)
    chi_right = len(RV) - len(RE) + len(RF)
    chi_q = Vq - Eq + Fq
    # For each glued circle, chi(S^1)=0; no Euler correction.
    expected_chi = chi_left + chi_right
    if chi_q != expected_chi:
        raise AssertionError(f"quotient Euler characteristic {chi_q} != sum {expected_chi}")

    return {
        "quotient_counts": {"vertices": Vq, "edges": Eq, "faces": Fq, "euler_characteristic": chi_q},
        "input_euler": {"left": chi_left, "right": chi_right, "sum": expected_chi},
        "identifications": {
            "vertex_classes": [sorted(map(repr, [x for x in LV if vertex_uf.find(("L", x)) == root] +
                                                   [x for x in RV if vertex_uf.find(("R", x)) == root]))
                               for root in quotient_vertices],
            "glued_boundary_pairs": len(boundary_pairs),
            "orientation": "reversing",
        },
        "quotient_faces": quotient_faces,
        "unpaired_left_boundaries": sorted(set(range(len(lbc))) - used_l),
        "unpaired_right_boundaries": sorted(set(range(len(rbc))) - used_r),
        "theorem_scope": (
            "gluing finite CW complexes along homeomorphic boundary subcomplexes "
            "produces a quotient CW complex; the result need not be regular"
        ),
    }


def _polygon(prefix):
    vs = [f"{prefix}v{i}" for i in range(4)]
    es = [f"{prefix}e{i}" for i in range(4)]
    edges = {es[i]: (vs[i], vs[(i + 1) % 4]) for i in range(4)}
    return {
        "vertices": vs,
        "edges": edges,
        "faces": [[(e, 1) for e in es]],
        "boundary_components": [{"vertices": vs, "edges": es}],
    }


def verify():
    disk_a, disk_b = _polygon("a"), _polygon("b")
    sphere = glue_along_boundary_circles(disk_a, disk_b, [(0, 0)], [0])
    assert sphere["quotient_counts"] == {
        "vertices": 4, "edges": 4, "faces": 2, "euler_characteristic": 2
    }
    # A square annulus: two 4-edge boundary cycles and four rectangular faces.
    ov = [f"o{i}" for i in range(4)]
    iv = [f"i{i}" for i in range(4)]
    outer = [f"oe{i}" for i in range(4)]
    inner = [f"ie{i}" for i in range(4)]
    radial = [f"r{i}" for i in range(4)]
    ann_edges = {}
    for i in range(4):
        ann_edges[outer[i]] = (ov[i], ov[(i + 1) % 4])
        ann_edges[inner[i]] = (iv[i], iv[(i + 1) % 4])
        ann_edges[radial[i]] = (ov[i], iv[i])
    ann_faces = []
    for i in range(4):
        j = (i + 1) % 4
        ann_faces.append([
            (outer[i], 1), (radial[j], 1),
            (inner[i], -1), (radial[i], -1)
        ])
    annulus = {
        "vertices": ov + iv,
        "edges": ann_edges,
        "faces": ann_faces,
        "boundary_components": [
            {"vertices": ov, "edges": outer},
            {"vertices": iv, "edges": inner},
        ],
    }
    # Glue a disk to the outer boundary; the remaining inner boundary survives.
    disk = _polygon("d")
    joined = glue_along_boundary_circles(annulus, disk, [(0, 0)], [2])
    assert joined["quotient_counts"] == {
        "vertices": 8, "edges": 12, "faces": 5, "euler_characteristic": 1
    }
    return {"two_disks_sphere": sphere["quotient_counts"],
            "annulus_plus_disk": joined["quotient_counts"],
            "scope": "boundary-subcomplex gluing; face attachments retained as quotient words"}


if __name__ == "__main__":
    print(verify())
