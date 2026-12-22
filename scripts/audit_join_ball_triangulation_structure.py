"""Combinatorial facet-incidence audit for the join of a path and a 3-cycle."""
from __future__ import annotations
from collections import Counter
from dataclasses import dataclass

@dataclass(frozen=True)
class JoinBallTriangulationStructureAudit:
    errors: tuple[str,...]
    tetrahedra: int
    distinct_triangular_facets: int
    boundary_facets: int
    internal_facets: int
    @property
    def structurally_valid(self):
        return not self.errors

def audit_join_ball_triangulation_structure(path_vertices,circle_vertices):
    errors=[]
    if len(path_vertices)!=6 or len(set(path_vertices))!=6:
        return JoinBallTriangulationStructureAudit(("path must have six distinct vertices",),0,0,0,0)
    if len(circle_vertices)!=3 or len(set(circle_vertices))!=3:
        return JoinBallTriangulationStructureAudit(("circle must have three distinct vertices",),0,0,0,0)
    if set(path_vertices)&set(circle_vertices):
        return JoinBallTriangulationStructureAudit(("path and circle vertex sets must be disjoint",),0,0,0,0)
    tets=[]
    for a,b in zip(path_vertices,path_vertices[1:]):
        for j in range(3):
            tets.append(tuple(sorted((a,b,circle_vertices[j],circle_vertices[(j+1)%3]))))
    if len(set(tets))!=15:
        errors.append("join construction did not produce 15 distinct tetrahedra")
    incidence=Counter()
    for tet in tets:
        if len(tet)!=4:
            errors.append("tetrahedron has repeated vertices")
            continue
        for i in range(4):
            incidence[tuple(v for j,v in enumerate(tet) if j!=i)]+=1
    boundary=set()
    for endpoint in (path_vertices[0],path_vertices[-1]):
        for j in range(3):
            boundary.add(tuple(sorted((endpoint,circle_vertices[j],circle_vertices[(j+1)%3]))))
    for face,count in incidence.items():
        expected=1 if face in boundary else 2
        if count!=expected:
            errors.append(f"facet {face} has incidence {count}, expected {expected}")
    missing=boundary-set(incidence)
    if missing:
        errors.append(f"expected boundary facets missing: {tuple(sorted(missing))}")
    extra_boundary={face for face,count in incidence.items() if count==1}-boundary
    if extra_boundary:
        errors.append(f"unexpected boundary facets: {tuple(sorted(extra_boundary))}")
    if any(count>2 for count in incidence.values()):
        errors.append("some triangular facet is incident to more than two tetrahedra")
    boundary_count=sum(count==1 for count in incidence.values())
    internal_count=sum(count==2 for count in incidence.values())
    if (len(tets),len(incidence),boundary_count,internal_count)!=(15,33,6,27):
        errors.append("join facet inventory does not match expected counts (15,33,6,27)")
    return JoinBallTriangulationStructureAudit(tuple(errors),len(tets),len(incidence),boundary_count,internal_count)