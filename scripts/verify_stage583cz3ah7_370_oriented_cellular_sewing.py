#!/usr/bin/env python3
"""AH.7.370: orientation-aware quotient of two polygonal surface cellulations.

The operation glues one declared boundary component from each oriented patch,
constructs quotient vertices/edges/faces, and checks the resulting surface
incidences and Euler genus. It is a CW/cellular construction, not by itself a
proof that a particular knot diagram has been reconstructed.
"""


class UnionFind:
    def __init__(self, items):
        self.parent = {x: x for x in items}

    def find(self, x):
        if x not in self.parent:
            raise ValueError(f"unknown vertex: {x}")
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.parent[b] = a


def oriented_ends(edges, ref):
    eid, sign = ref
    if eid not in edges or sign not in (-1, 1):
        raise ValueError("invalid oriented edge reference")
    u, v = edges[eid]
    return (u, v) if sign == 1 else (v, u)


def closed_walk(edges, walk, vertex_map=None):
    if not walk:
        raise ValueError("walk must be nonempty")
    ends = []
    for ref in walk:
        u, v = oriented_ends(edges, ref)
        if vertex_map is not None:
            u, v = vertex_map(u), vertex_map(v)
        ends.append((u, v))
    if any(ends[i][1] != ends[(i + 1) % len(ends)][0]
           for i in range(len(ends))):
        raise ValueError("edge references do not form a closed oriented walk")
    return ends


def validate_surface(surface):
    required = {"vertices", "edges", "faces", "boundary_cycles"}
    if not isinstance(surface, dict) or set(surface) != required:
        raise ValueError("surface fields must be vertices, edges, faces, boundary_cycles")
    vertices = surface["vertices"]
    edges = surface["edges"]
    faces = surface["faces"]
    boundaries = surface["boundary_cycles"]
    if len(vertices) != len(set(vertices)):
        raise ValueError("duplicate vertices")
    vertex_set = set(vertices)
    if not isinstance(edges, dict) or not edges:
        raise ValueError("surface must contain edges")
    if not isinstance(faces, list) or not faces:
        raise ValueError("surface must contain faces")

    for eid, ends in edges.items():
        if not isinstance(ends, (tuple, list)) or len(ends) != 2:
            raise ValueError("each edge must have two endpoints")
        if ends[0] not in vertex_set or ends[1] not in vertex_set:
            raise ValueError("edge endpoint is not a vertex")

    incidence = {eid: [] for eid in edges}
    for face_index, face in enumerate(faces):
        if not isinstance(face, (tuple, list)) or len(face) < 3:
            raise ValueError("each polygonal face needs at least three sides")
        closed_walk(edges, face)
        for eid, sign in face:
            if eid not in edges or sign not in (-1, 1):
                raise ValueError("invalid face edge reference")
            incidence[eid].append((face_index, sign))
            if len(incidence[eid]) > 2:
                raise ValueError("an edge has more than two incident face sides")
    for eid, uses in incidence.items():
        if len(uses) == 2 and uses[0][1] == uses[1][1]:
            raise ValueError(f"face orientations disagree across interior edge {eid}")

    boundary_edge_occurrences = {}
    for cycle in boundaries:
        if not isinstance(cycle, (tuple, list)) or len(cycle) < 3:
            raise ValueError("each boundary component needs at least three sides")
        closed_walk(edges, cycle)
        for eid, sign in cycle:
            if eid not in edges or sign not in (-1, 1):
                raise ValueError("invalid boundary edge reference")
            boundary_edge_occurrences[eid] = boundary_edge_occurrences.get(eid, 0) + 1
            if boundary_edge_occurrences[eid] > 1:
                raise ValueError("boundary edge appears more than once")
    one_sided = {eid for eid, uses in incidence.items() if len(uses) == 1}
    if set(boundary_edge_occurrences) != one_sided:
        raise ValueError("declared boundary cycles must cover exactly the one-sided face edges")

    # The patch is required to be a connected surface, not a disjoint union.
    adjacency = {v: set() for v in vertex_set}
    for u, v in edges.values():
        adjacency[u].add(v)
        adjacency[v].add(u)
    unseen = set(vertex_set)
    components = 0
    while unseen:
        components += 1
        root = next(iter(unseen))
        unseen.remove(root)
        stack = [root]
        while stack:
            u = stack.pop()
            for v in adjacency[u] & unseen:
                unseen.remove(v)
                stack.append(v)
    if components != 1:
        raise ValueError("input patch must be connected")
    return True


def glue_cellulations(A, B, cycle_a, cycle_b, offset=0):
    """Glue boundary cycles by reverse orientation and construct the CW quotient.

    If the selected boundary references are (e_a,s_a) and (e_b,s_b),
    the base orientation of e_b maps to (-s_a*s_b) times the base
    orientation of e_a. This sign is essential when edge storage orientations
    are independently reversed.
    """
    validate_surface(A)
    validate_surface(B)
    if set(A["vertices"]) & set(B["vertices"]):
        raise ValueError("vertex identifiers must be disjoint between patches")
    if set(A["edges"]) & set(B["edges"]):
        raise ValueError("edge identifiers must be disjoint between patches")
    if cycle_a not in A["boundary_cycles"] or cycle_b not in B["boundary_cycles"]:
        raise ValueError("selected cycles must be declared boundary components")
    if len(cycle_a) != len(cycle_b):
        raise ValueError("boundary cycles require a common subdivision")
    n = len(cycle_a)
    if not isinstance(offset, int) or not 0 <= offset < n:
        raise ValueError("invalid cyclic offset")

    uf = UnionFind(list(A["vertices"]) + list(B["vertices"]))
    paired_edges = {}
    paired_edge_data = []
    used_a, used_b = set(), set()
    for i, (ea, sa) in enumerate(cycle_a):
        eb, sb = cycle_b[(offset - i) % n]
        if ea in used_a or eb in used_b:
            raise ValueError("boundary edge pairing is not bijective")
        used_a.add(ea)
        used_b.add(eb)
        a0, a1 = oriented_ends(A["edges"], (ea, sa))
        b0, b1 = oriented_ends(B["edges"], (eb, sb))
        # Reverse the induced boundary direction: start_A ~ end_B.
        uf.union(a0, b1)
        uf.union(a1, b0)
        # Base orientation of eb, expressed in the base orientation of ea.
        orientation_factor = -sa * sb
        paired_edges[eb] = (ea, orientation_factor)
        paired_edge_data.append((ea, eb, sa, sb, orientation_factor))

    if len(used_a) != n or len(used_b) != n:
        raise ValueError("incomplete boundary edge pairing")

    vertex_map = uf.find
    quotient_vertices = {vertex_map(v) for v in A["vertices"] + B["vertices"]}
    quotient_edges = {}
    for eid, ends in A["edges"].items():
        quotient_edges[eid] = tuple(vertex_map(v) for v in ends)
    for eid, ends in B["edges"].items():
        if eid in paired_edges:
            continue
        quotient_edges[eid] = tuple(vertex_map(v) for v in ends)

    def remap_face(face, from_b=False):
        result = []
        for eid, sign in face:
            if from_b and eid in paired_edges:
                representative, factor = paired_edges[eid]
                result.append((representative, sign * factor))
            else:
                result.append((eid, sign))
        return result

    quotient_faces = [remap_face(face) for face in A["faces"]]
    quotient_faces.extend(remap_face(face, from_b=True) for face in B["faces"])

    remaining_boundaries = []
    for patch, selected, from_b in ((A, cycle_a, False), (B, cycle_b, True)):
        for cycle in patch["boundary_cycles"]:
            if cycle != selected:
                remaining_boundaries.append([
                    (paired_edges[eid][0], sign * paired_edges[eid][1])
                    if from_b and eid in paired_edges else (eid, sign)
                    for eid, sign in cycle
                ])

    # Recheck all face and boundary walks after quotienting vertices and edges.
    quotient_edge_map = quotient_edges
    for face in quotient_faces:
        closed_walk(quotient_edge_map, face)
    for cycle in remaining_boundaries:
        closed_walk(quotient_edge_map, cycle)

    incidence = {eid: [] for eid in quotient_edges}
    for fi, face in enumerate(quotient_faces):
        for eid, sign in face:
            incidence[eid].append((fi, sign))
    for eid, uses in incidence.items():
        if len(uses) not in (1, 2):
            raise ValueError(f"quotient edge {eid} has invalid face incidence count {len(uses)}")
        if len(uses) == 2 and uses[0][1] == uses[1][1]:
            raise ValueError(f"quotient face orientations disagree across edge {eid}")
    boundary_edges = [eid for cycle in remaining_boundaries for eid, _ in cycle]
    one_sided = {eid for eid, uses in incidence.items() if len(uses) == 1}
    if set(boundary_edges) != one_sided or len(boundary_edges) != len(set(boundary_edges)):
        raise ValueError("quotient boundary cycles do not match one-sided face edges")

    # The quotient 1-skeleton must be connected for the genus formula below.
    adjacency = {v: set() for v in quotient_vertices}
    for u, v in quotient_edges.values():
        adjacency[u].add(v)
        adjacency[v].add(u)
    unseen = set(quotient_vertices)
    components = 0
    while unseen:
        components += 1
        root = next(iter(unseen))
        unseen.remove(root)
        stack = [root]
        while stack:
            u = stack.pop()
            for v in adjacency[u] & unseen:
                unseen.remove(v)
                stack.append(v)
    if components != 1:
        raise ValueError("quotient surface is disconnected")

    V, E, F = len(quotient_vertices), len(quotient_edges), len(quotient_faces)
    b = len(remaining_boundaries)
    chi = V - E + F
    numerator = 2 - b - chi
    if numerator < 0 or numerator % 2:
        raise ValueError("Euler data incompatible with connected orientable surface")
    genus = numerator // 2
    return {
        "vertices": V, "edges": E, "faces": F,
        "boundary_components": b, "euler_characteristic": chi, "genus": genus,
        "paired_edges": paired_edge_data,
        "quotient_vertices": sorted(quotient_vertices, key=str),
        "quotient_edges": quotient_edges,
        "face_boundaries": quotient_faces,
        "remaining_boundary_cycles": remaining_boundaries,
        "orientation_factors": {eb: factor for eb, (_, factor) in paired_edges.items()},
        "scope": "orientation-aware quotient cellulation; no knot-diagram identification is implied",
    }


def square_disk(prefix):
    vertices = [f"{prefix}v{i}" for i in range(4)]
    edges = {f"{prefix}e{i}": (vertices[i], vertices[(i + 1) % 4]) for i in range(4)}
    cycle = [(f"{prefix}e{i}", 1) for i in range(4)]
    return {"vertices": vertices, "edges": edges, "faces": [cycle], "boundary_cycles": [cycle]}


def verify():
    a, b = square_disk("a"), square_disk("b")
    result = glue_cellulations(a, b, a["boundary_cycles"][0], b["boundary_cycles"][0])
    assert (result["vertices"], result["edges"], result["faces"]) == (4, 4, 2)
    assert (result["boundary_components"], result["euler_characteristic"], result["genus"]) == (0, 2, 0)
    return {
        "two_square_disks": {k: result[k] for k in
            ("vertices", "edges", "faces", "boundary_components", "euler_characteristic", "genus")},
        "orientation_factors": result["orientation_factors"],
        "scope": result["scope"],
    }


if __name__ == "__main__":
    print(verify())
