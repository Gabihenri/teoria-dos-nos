#!/usr/bin/env python3
"""AH.7.379: classify surfaces after boundary gluing and common refinement."""
import importlib.util
from pathlib import Path


def _load(filename, module_name):
    path = Path(__file__).resolve().parent / filename
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH374 = _load("verify_stage583cz3ah7_374_boundary_cw_gluing.py", "ah7379_374")
AH376 = _load("verify_stage583cz3ah7_376_common_boundary_refinement.py", "ah7379_376")
AH377 = _load("verify_stage583cz3ah7_377_surface_classification.py", "ah7379_377")
AH375 = _load("verify_stage583cz3ah7_375_ribbon_to_cw_gluing.py", "ah7379_375")


class UnionFind:
    def __init__(self):
        self.parent = {}

    def add(self, value):
        self.parent.setdefault(value, value)

    def find(self, value):
        self.add(value)
        if self.parent[value] != value:
            self.parent[value] = self.find(self.parent[value])
        return self.parent[value]

    def union(self, left, right):
        a, b = self.find(left), self.find(right)
        if a != b:
            self.parent[b] = a


def quotient_surface_complex(left, right, boundary_pairs, offsets=None):
    """Build quotient cell data, retaining endpoint maps for AH.7.377."""
    # Validate both operands as connected compact surfaces before gluing;
    # otherwise an arbitrary 2-complex could be silently repaired by a cap.
    left_classification = AH377.classify_surface(left)
    right_classification = AH377.classify_surface(right)
    # Reuse the established CW validation, subdivision and Euler checks.
    refined_left, refined_right, targets = AH376.refine_paired_boundaries(
        left, right, boundary_pairs
    )
    AH374._validate_complex(refined_left, "left")
    AH374._validate_complex(refined_right, "right")
    lbc, rbc = refined_left["boundary_components"], refined_right["boundary_components"]
    if not boundary_pairs:
        raise ValueError("at least one boundary-component pair is required")
    if offsets is None:
        offsets = [0] * len(boundary_pairs)
    if len(offsets) != len(boundary_pairs):
        raise ValueError("one offset is required per boundary pair")

    vuf, euf = UnionFind(), UnionFind()
    for v in refined_left["vertices"]:
        vuf.add(("L", v))
    for v in refined_right["vertices"]:
        vuf.add(("R", v))
    for e in refined_left["edges"]:
        euf.add(("L", e))
    for e in refined_right["edges"]:
        euf.add(("R", e))

    used_l, used_r = set(), set()
    for (li, ri), offset in zip(boundary_pairs, offsets):
        if not (0 <= li < len(lbc) and 0 <= ri < len(rbc)):
            raise ValueError("boundary component index out of range")
        if li in used_l or ri in used_r:
            raise ValueError("a boundary component cannot be paired more than once")
        used_l.add(li)
        used_r.add(ri)
        lc, rc = lbc[li], rbc[ri]
        n = len(lc["edges"])
        if n != len(rc["edges"]):
            raise AssertionError("common refinement failed to equalize boundary subdivisions")
        if not isinstance(offset, int) or not (0 <= offset < n):
            raise ValueError("offset must be an integer in the cyclic range")
        for i in range(n):
            vuf.union(("L", lc["vertices"][i]), ("R", rc["vertices"][(offset-i) % n]))
            euf.union(("L", lc["edges"][i]), ("R", rc["edges"][(offset-i-1) % n]))

    tagged_edges = ([("L", e) for e in refined_left["edges"]] +
                    [("R", e) for e in refined_right["edges"]])
    classes = {}
    for tagged in tagged_edges:
        classes.setdefault(euf.find(tagged), []).append(tagged)

    def endpoints(tagged):
        side, eid = tagged
        source = refined_left if side == "L" else refined_right
        u, v = source["edges"][eid]
        return (vuf.find((side, u)), vuf.find((side, v)))

    quotient_edges = {}
    for root, members in classes.items():
        canonical = members[0]
        canonical_ends = endpoints(canonical)
        if any(endpoints(member) not in (canonical_ends, canonical_ends[::-1])
               for member in members[1:]):
            raise AssertionError("identified edge endpoints are incompatible")
        quotient_edges[root] = canonical_ends

    quotient_faces = []
    for side, source in (("L", refined_left), ("R", refined_right)):
        for word in source["faces"]:
            rewritten = []
            for eid, sign in word:
                tagged = (side, eid)
                root = euf.find(tagged)
                canonical = classes[root][0]
                same = endpoints(tagged) == endpoints(canonical)
                reverse = endpoints(tagged) == endpoints(canonical)[::-1]
                if not (same or reverse):
                    raise AssertionError("cannot orient quotient face incidence")
                rewritten.append((root, sign if same else -sign))
            quotient_faces.append(rewritten)

    quotient_vertices = sorted(
        {vuf.find(("L", v)) for v in refined_left["vertices"]} |
        {vuf.find(("R", v)) for v in refined_right["vertices"]},
        key=repr,
    )
    complex_data = {
        "vertices": quotient_vertices,
        "edges": quotient_edges,
        "faces": quotient_faces,
    }
    # AH.7.377 independently derives boundary circles from one-sided edges
    # and verifies links, connectedness and orientability.
    complex_data["boundary_components"] = derive_boundary_components(complex_data)
    classification = AH377.classify_surface(complex_data)
    chi_left = len(left["vertices"]) - len(left["edges"]) + len(left["faces"])
    chi_right = len(right["vertices"]) - len(right["edges"]) + len(right["faces"])
    expected_chi = chi_left + chi_right
    if classification["counts"]["euler_characteristic"] != expected_chi:
        raise AssertionError("surface classifier and gluing Euler counts disagree")
    return {
        "complex": complex_data,
        "classification": classification,
        "input_classifications": {
            "left": left_classification["classification"],
            "right": right_classification["classification"],
        },
        "refinement": targets,
        "euler_before_gluing": {"left": chi_left, "right": chi_right},
        "euler_after_gluing": classification["counts"]["euler_characteristic"],
        "paired_boundary_components": len(boundary_pairs),
        "unpaired_boundaries": {
            "left": len(lbc) - len(used_l),
            "right": len(rbc) - len(used_r),
        },
        "theorem_scope": "finite compact surfaces glued by orientation-reversing PL maps of boundary circles",
    }


def derive_boundary_components(complex_data):
    """Recover oriented cyclic boundary subcomplexes from one-sided face edges."""
    from collections import defaultdict
    incidence = {edge: 0 for edge in complex_data["edges"]}
    for face in complex_data["faces"]:
        for edge, _sign in face:
            incidence[edge] += 1
    boundary_edges = {edge for edge, count in incidence.items() if count == 1}
    adjacency = defaultdict(list)
    for edge in boundary_edges:
        u, v = complex_data["edges"][edge]
        adjacency[u].append(edge)
        adjacency[v].append(edge)
    if any(len(items) != 2 for items in adjacency.values()):
        raise ValueError("quotient boundary is not a disjoint union of cycles")
    unseen = set(boundary_edges)
    components = []
    while unseen:
        first = min(unseen, key=repr)
        start = complex_data["edges"][first][0]
        current, previous_edge = start, None
        vertices, edges = [], []
        while True:
            candidates = [edge for edge in adjacency[current]
                         if edge != previous_edge and edge in unseen]
            if not candidates:
                if current == start:
                    break
                raise ValueError("boundary traversal ended before closing a cycle")
            edge = min(candidates, key=repr)
            u, v = complex_data["edges"][edge]
            following = v if u == current else u
            vertices.append(current)
            edges.append(edge)
            unseen.remove(edge)
            previous_edge, current = edge, following
            if current == start:
                break
        if len(vertices) != len(edges) or len(vertices) < 2:
            raise ValueError("invalid boundary cycle recovered from quotient")
        components.append({"vertices": vertices, "edges": edges})
    return components


def compose_ribbon_surfaces(left_ribbon, right_ribbon, boundary_pairs, offsets=None):
    left = AH375.ribbon_to_cw_complex(*left_ribbon)["complex"]
    right = AH375.ribbon_to_cw_complex(*right_ribbon)["complex"]
    return quotient_surface_complex(left, right, boundary_pairs, offsets)


def _polygon(prefix, n):
    vertices = [f"{prefix}v{i}" for i in range(n)]
    edges = [f"{prefix}e{i}" for i in range(n)]
    return {
        "vertices": vertices,
        "edges": {edges[i]: (vertices[i], vertices[(i+1) % n]) for i in range(n)},
        "faces": [[(edge, 1) for edge in edges]],
        "boundary_components": [{"vertices": vertices, "edges": edges}],
    }


def _annulus(prefix):
    outer = [f"{prefix}o{i}" for i in range(4)]
    inner = [f"{prefix}i{i}" for i in range(4)]
    oe = [f"{prefix}oe{i}" for i in range(4)]
    ie = [f"{prefix}ie{i}" for i in range(4)]
    radial = [f"{prefix}r{i}" for i in range(4)]
    edges = {}
    faces = []
    for i in range(4):
        j = (i+1) % 4
        edges[oe[i]] = (outer[i], outer[j])
        edges[ie[i]] = (inner[i], inner[j])
        edges[radial[i]] = (outer[i], inner[i])
        faces.append([(oe[i], 1), (radial[j], 1), (ie[i], -1), (radial[i], -1)])
    return {
        "vertices": outer + inner,
        "edges": edges,
        "faces": faces,
        "boundary_components": [
            {"vertices": outer, "edges": oe},
            {"vertices": inner, "edges": ie},
        ],
    }


def verify():
    disk_a, disk_b = _polygon("da", 4), _polygon("db", 4)
    sphere = quotient_surface_complex(disk_a, disk_b, [(0, 0)])
    assert sphere["classification"]["classification"] == {"type": "orientable", "genus": 0}
    assert sphere["classification"]["counts"]["boundary_components"] == 0
    assert sphere["euler_after_gluing"] == 2

    annulus, disk = _annulus("a"), _polygon("d", 4)
    capped = quotient_surface_complex(annulus, disk, [(0, 0)], [2])
    assert capped["classification"]["classification"] == {"type": "orientable", "genus": 0}
    assert capped["classification"]["counts"]["boundary_components"] == 1
    assert capped["euler_after_gluing"] == 1

    annulus_a, annulus_b = _annulus("x"), _annulus("y")
    double_annulus = quotient_surface_complex(annulus_a, annulus_b, [(0, 0)])
    assert double_annulus["classification"]["classification"] == {"type": "orientable", "genus": 0}
    assert double_annulus["classification"]["counts"]["boundary_components"] == 2
    assert double_annulus["euler_after_gluing"] == 0

    return {
        "disk_plus_disk": {"classification": sphere["classification"]["classification"],
                           "counts": sphere["classification"]["counts"]},
        "annulus_plus_disk": {"classification": capped["classification"]["classification"],
                              "counts": capped["classification"]["counts"]},
        "annulus_plus_annulus": {"classification": double_annulus["classification"]["classification"],
                                 "counts": double_annulus["classification"]["counts"]},
        "status": "all three finite gluing/classification examples passed",
    }


if __name__ == "__main__":
    print(verify())
