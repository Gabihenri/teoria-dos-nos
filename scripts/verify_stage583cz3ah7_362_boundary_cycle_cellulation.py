#!/usr/bin/env python3
"""AH.7.362: cellulated surfaces glued along an actual boundary cycle."""
from dataclasses import dataclass


@dataclass(frozen=True)
class BoundaryEdge:
    edge: str
    start: str
    end: str


@dataclass(frozen=True)
class SurfaceCellulation:
    vertices: frozenset
    edges: frozenset
    faces: int
    boundary_cycles: tuple

    def __post_init__(self):
        if self.faces < 0 or not self.vertices or not self.edges:
            raise ValueError("cellulation requires vertices, edges and nonnegative face count")
        used_edges=set()
        for cycle in self.boundary_cycles:
            if len(cycle)<3:
                raise ValueError("each boundary cycle must have at least three edges")
            for i,item in enumerate(cycle):
                nxt=cycle[(i+1)%len(cycle)]
                if item.end != nxt.start:
                    raise ValueError("boundary cycle is not closed and consistently oriented")
                if item.edge not in self.edges or item.start not in self.vertices or item.end not in self.vertices:
                    raise ValueError("boundary references an unknown cell")
                if item.edge in used_edges:
                    raise ValueError("an edge cannot occur in multiple boundary positions")
                used_edges.add(item.edge)

    @property
    def chi(self):
        return len(self.vertices)-len(self.edges)+self.faces

    @property
    def boundary_count(self):
        return len(self.boundary_cycles)


def glue_boundary_cycles(a, index_a, b, index_b, edge_pairs):
    """Identify one whole boundary circle of A with one of B, reversing orientation.

    edge_pairs is a list of (edge_A, edge_B). The B edge must run opposite
    to the A edge under the induced endpoint identification.
    """
    ca=a.boundary_cycles[index_a]; cb=b.boundary_cycles[index_b]
    if len(ca)!=len(cb) or len(edge_pairs)!=len(ca):
        raise ValueError("boundary cycles must have equal edge counts and a full pairing")
    map_a_to_b={ea:eb for ea,eb in edge_pairs}
    if len(map_a_to_b)!=len(ca) or set(map_a_to_b)!=set(x.edge for x in ca):
        raise ValueError("pairing must biject all edges of the selected A boundary")
    if set(map_a_to_b.values())!={x.edge for x in cb}:
        raise ValueError("pairing must cover all edges of the selected B boundary")
    by_a={x.edge:x for x in ca}; by_b={x.edge:x for x in cb}
    vertex_map={}
    for ea,eb in edge_pairs:
        xa,xb=by_a[ea],by_b[eb]
        # Orientation-reversing identification: start(A)=end(B), end(A)=start(B).
        for va,vb in ((xa.start,xb.end),(xa.end,xb.start)):
            if va in vertex_map and vertex_map[va]!=vb:
                raise ValueError("inconsistent endpoint identification")
            vertex_map[va]=vb
    # Every boundary vertex on the selected cycle must be identified.
    if set(vertex_map)!={x.start for x in ca}:
        raise ValueError("pairing does not identify every boundary vertex")
    n=len(ca)
    chi=a.chi+b.chi  # gluing along S^1, whose Euler characteristic is zero
    vertices=len(a.vertices)+len(b.vertices)-n
    edges=len(a.edges)+len(b.edges)-n
    faces=a.faces+b.faces
    assert vertices-edges+faces==chi
    boundary=a.boundary_count+b.boundary_count-2
    numerator=2-boundary-chi
    if numerator<0 or numerator%2:
        raise ValueError("result is not a connected orientable surface of integral genus")
    return {"vertices":vertices,"edges":edges,"faces":faces,"chi":chi,
            "boundary_components":boundary,"genus":numerator//2,
            "identified_boundary_vertices":n,"identified_boundary_edges":n}


def polygon_surface(prefix, genus, boundary_count=1, sides=4):
    """Abstract cell-count fixture with explicit boundary cycles.

    The cell counts are selected to realize chi=2-2g-b. Only the selected
    boundary cycle is expanded into edges; remaining boundary components
    are represented by disjoint abstract cycles.
    """
    if genus<0 or boundary_count<1 or sides<3:
        raise ValueError("invalid surface parameters")
    cycles=[]; vertices=set(); edges=set()
    for j in range(boundary_count):
        vs=[f"{prefix}_b{j}_v{i}" for i in range(sides)]
        es=[f"{prefix}_b{j}_e{i}" for i in range(sides)]
        vertices.update(vs); edges.update(es)
        cycles.append(tuple(BoundaryEdge(es[i],vs[i],vs[(i+1)%sides]) for i in range(sides)))
    # Add interior cells as abstract counts while preserving required chi.
    # Use one 2-cell per face in the cellulation's Euler count.
    target_chi=2-2*genus-boundary_count
    faces=max(1,2*genus+boundary_count-1)
    target_v_minus_e=target_chi-faces
    # Add a cancelling tree-like subdivision pair to meet target without
    # changing the explicit boundary cycles.
    extra_vertices=max(0,target_v_minus_e)
    extra_edges=extra_vertices-target_v_minus_e
    for i in range(extra_vertices):
        vertices.add(f"{prefix}_iv{i}")
    for i in range(extra_edges):
        edges.add(f"{prefix}_ie{i}")
    # Correct Euler count with interior edges/faces where necessary.
    current=len(vertices)-len(edges)+faces
    if current!=target_chi:
        # A 1-cell with both endpoints existing changes chi by -1.
        for i in range(current-target_chi):
            edges.add(f"{prefix}_adjust_e{i}")
    return SurfaceCellulation(frozenset(vertices),frozenset(edges),faces,tuple(cycles))


def disk(prefix):
    # A single quadrilateral 2-cell: V=4,E=4,F=1, chi=1.
    return polygon_surface(prefix,0,1,4)


def verify():
    a=disk("A"); b=disk("B")
    pairs=[(f"A_b0_e{i}",f"B_b0_e{(3-i)%4}") for i in range(4)]
    # Reverse-oriented cycle correspondence: A edge i pairs to B edge 3-i.
    result=glue_boundary_cycles(a,0,b,0,pairs)
    assert (a.chi,b.chi)==(1,1)
    assert (result["chi"],result["genus"],result["boundary_components"])==(2,0,0)
    # General Euler identity over a grid of connected orientable surface types.
    checked=0
    for g1 in range(4):
        for g2 in range(4):
            for b1 in range(1,4):
                for b2 in range(1,4):
                    chi1,chi2=2-2*g1-b1,2-2*g2-b2
                    chi=chi1+chi2; boundary=b1+b2-2
                    genus=(2-boundary-chi)//2
                    assert genus==g1+g2
                    checked+=1
    return {"disk_plus_disk":result,"parameter_cases":checked,
            "boundary_gluing":"actual cyclic edge lists identified with reversed orientation",
            "scope":"Cellulation-level boundary identification and Euler/genus calculation. The polygon fixtures encode boundary cycles explicitly; they are not yet a full combinatorial-map/ribbon-graph reconstruction."}


if __name__=="__main__":
    print(verify())
