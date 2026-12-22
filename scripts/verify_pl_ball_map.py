"""Exact checker for a simplicial PL homeomorphism between triangulated 3-balls.

The checker verifies the combinatorial and orientation-preserving simplicial
bijection and pointwise-fixed boundary vertices. The assertion that the
provided complexes are genuine triangulations of 3-balls is an explicit
input hypothesis, not inferred by this module.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from typing import TypeAlias

Q: TypeAlias = Fraction
Point3: TypeAlias = tuple[Q,Q,Q]
Tetrahedron: TypeAlias = tuple[int,int,int,int]

@dataclass(frozen=True)
class PLBallMapCertificate:
    source_vertices: tuple[Point3,...]
    target_vertices: tuple[Point3,...]
    source_tetrahedra: tuple[Tetrahedron,...]
    target_tetrahedra: tuple[Tetrahedron,...]
    vertex_map: tuple[int,...]
    boundary_vertices: tuple[int,...]
    source_arcs: tuple[tuple[int,...],...] = ()
    target_arcs: tuple[tuple[int,...],...] = ()

@dataclass(frozen=True)
class PLBallMapAudit:
    errors: tuple[str,...]
    mapped_tetrahedra: int
    boundary_vertices_fixed: int
    orientation_checks: int
    marked_arcs_checked: int = 0

    @property
    def certified_relative_pl_homeomorphism(self) -> bool:
        return not self.errors


def _det(a: Point3,b: Point3,c: Point3) -> Q:
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            - b[0]*(a[1]*c[2]-a[2]*c[1])
            + c[0]*(a[1]*b[2]-a[2]*b[1]))


def audit_pl_ball_map(cert: PLBallMapCertificate) -> PLBallMapAudit:
    errors: list[str] = []
    ns, nt = len(cert.source_vertices), len(cert.target_vertices)
    if ns != nt or len(cert.vertex_map) != ns:
        return PLBallMapAudit(("vertex map must be a bijection between equal-size vertex sets",),0,0,0)
    if set(cert.vertex_map) != set(range(nt)):
        errors.append("vertex map is not bijective")
    if len(set(cert.boundary_vertices)) != len(cert.boundary_vertices):
        errors.append("boundary vertex list contains duplicates")
    fixed = 0
    for v in cert.boundary_vertices:
        if not 0 <= v < ns:
            errors.append(f"boundary vertex index out of range: {v}")
        elif cert.vertex_map[v] == v:
            fixed += 1
        else:
            errors.append(f"boundary vertex {v} is not fixed")
    source_set: set[tuple[int,...]] = set()
    target_set: set[tuple[int,...]] = set()
    for label, tetrahedra, n, store in (
        ("source",cert.source_tetrahedra,ns,source_set),
        ("target",cert.target_tetrahedra,nt,target_set),
    ):
        for tet in tetrahedra:
            if len(tet)!=4 or len(set(tet))!=4 or any(v<0 or v>=n for v in tet):
                errors.append(f"{label} contains invalid tetrahedron {tet}")
                continue
            key=tuple(sorted(tet))
            if key in store:
                errors.append(f"{label} contains duplicate tetrahedron {key}")
            store.add(key)
    if len(source_set)!=len(cert.source_tetrahedra) or len(target_set)!=len(cert.target_tetrahedra):
        errors.append("tetrahedral complex contains invalid or duplicate cells")
    mapped=0
    orientations=0
    if not errors or (source_set and target_set):
        mapped_set=set()
        for tet in cert.source_tetrahedra:
            if any(v<0 or v>=ns for v in tet) or len(set(tet))!=4:
                continue
            image=tuple(cert.vertex_map[v] for v in tet)
            key=tuple(sorted(image))
            if key not in target_set:
                errors.append(f"source tetrahedron {tet} maps to no target tetrahedron")
                continue
            mapped_set.add(key)
            a,b,c,d=(cert.source_vertices[v] for v in tet)
            A,B,C,D=(cert.target_vertices[cert.vertex_map[v]] for v in tet)
            source_det=_det(tuple(b[i]-a[i] for i in range(3)),
                            tuple(c[i]-a[i] for i in range(3)),
                            tuple(d[i]-a[i] for i in range(3)))
            target_det=_det(tuple(B[i]-A[i] for i in range(3)),
                            tuple(C[i]-A[i] for i in range(3)),
                            tuple(D[i]-A[i] for i in range(3)))
            if source_det==0 or target_det==0:
                errors.append(f"degenerate geometric tetrahedron at {tet}")
            elif source_det*target_det<=0:
                errors.append(f"orientation is not preserved at tetrahedron {tet}")
            else:
                orientations+=1
            mapped+=1
        if mapped_set != target_set:
            errors.append("simplicial map is not onto target tetrahedra")
    if len(cert.source_arcs) != len(cert.target_arcs):
        errors.append("source and target marked arc counts differ")
    arc_checks = 0
    source_edges = {tuple(sorted((a,b))) for tet in cert.source_tetrahedra
                    for i,a in enumerate(tet) for b in tet[i+1:]}
    target_edges = {tuple(sorted((a,b))) for tet in cert.target_tetrahedra
                    for i,a in enumerate(tet) for b in tet[i+1:]}
    for index, (source_arc, target_arc) in enumerate(zip(cert.source_arcs, cert.target_arcs)):
        if len(source_arc) < 2 or len(target_arc) < 2:
            errors.append(f"marked arc {index} has fewer than two vertices")
            continue
        if len(set(source_arc)) != len(source_arc) or len(set(target_arc)) != len(target_arc):
            errors.append(f"marked arc {index} repeats a vertex")
            continue
        if any(v < 0 or v >= ns for v in source_arc) or any(v < 0 or v >= nt for v in target_arc):
            errors.append(f"marked arc {index} has an out-of-range vertex")
            continue
        if any(tuple(sorted(edge)) not in source_edges for edge in zip(source_arc,source_arc[1:])):
            errors.append(f"source marked arc {index} is not in the source 1-skeleton")
            continue
        if any(tuple(sorted(edge)) not in target_edges for edge in zip(target_arc,target_arc[1:])):
            errors.append(f"target marked arc {index} is not in the target 1-skeleton")
            continue
        image = tuple(cert.vertex_map[v] for v in source_arc)
        if image != target_arc:
            errors.append(f"marked arc {index} is not mapped to its target path")
            continue
        arc_checks += 1
    return PLBallMapAudit(tuple(errors),mapped,fixed,orientations,arc_checks)
