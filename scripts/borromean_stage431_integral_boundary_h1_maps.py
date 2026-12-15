#!/usr/bin/env python3
"""Stage 431: exact integral boundary-to-core H1 maps in presentation coordinates.

The compact-core H1 is known to be free of rank three (Stage 430). A rational
basis of the left kernel of the integral relation matrix gives a map from the
cycle lattice to Q^3. Its image lattice is computed by column Hermite normal
form, producing exact Z^3 coordinates because Stage 430 proved the relation
lattice primitive (all nonzero Smith factors are 1).

For each boundary component, the verifier gives the induced map on a complete
integral graph-cycle presentation: source generators are fundamental cycles,
source relations are triangle boundaries, and the 3 x n integer matrix maps
those generators into H1(core;Z). This is an exact presentation-level map;
it does not yet choose a meridian/longitude basis on each torus.
"""
from collections import defaultdict
from math import lcm
import json
from pathlib import Path
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form
from sympy.polys.domains import ZZ
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import QQ
import borromean_semisimplicial_core as core

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"certificados/borromean_stage431_integral_boundary_h1_maps.json"
STAGE430=ROOT/"certificados/borromean_stage430_integral_core_h1_smith.json"

class DSU:
    def __init__(self,items): self.p={x:x for x in items}
    def find(self,x):
        if self.p[x]!=x:self.p[x]=self.find(self.p[x])
        return self.p[x]
    def union(self,a,b):
        a,b=self.find(a),self.find(b)
        if a!=b:self.p[b]=a

def rank_q(matrix):
    if not matrix:return 0
    return sp.Matrix(matrix).rank()

def graph_cycles(vertices,edges,edge_ends):
    vertices=sorted(vertices);edges=sorted(edges)
    dsu=DSU(vertices);tree=[]
    for e in edges:
        a,b=edge_ends[e]
        if dsu.find(a)!=dsu.find(b):
            dsu.union(a,b);tree.append(e)
    assert len(tree)==len(vertices)-1,(len(vertices),len(tree))
    adj=defaultdict(list)
    for e in tree:
        a,b=edge_ends[e]
        adj[a].append((b,e,1));adj[b].append((a,e,-1))
    chords=[e for e in edges if e not in set(tree)]
    cycles={}
    for chord in chords:
        a,b=edge_ends[chord]
        parent={b:None};queue=[b]
        for x in queue:
            if x==a:break
            for y,e,sgn in adj[x]:
                if y not in parent:
                    parent[y]=(x,e,sgn);queue.append(y)
        assert a in parent
        chain={chord:1};x=a
        while x!=b:
            prev,e,sgn=parent[x]
            chain[e]=chain.get(e,0)+sgn
            x=prev
        cycles[chord]={e:c for e,c in chain.items() if c}
    return chords,cycles,tree

def in_boundary_truncation(cell,tet,u):
    return cell[0]==tet and cell[1] in ("v","s","T") and cell[2]==u

def boundary_roots(groups):
    out=set()
    for root,g in groups.items():
        flag=g[0];tet=flag[0][0]
        if any(all(in_boundary_truncation(c,tet,u) for c in flag) for u in range(4)):
            out.add(root)
    return out

def boundary_components(groups,root_of,bnd):
    vertices=sorted(r for r in bnd if len(groups[r][0])==1)
    edges=sorted(r for r in bnd if len(groups[r][0])==2)
    faces=sorted(r for r in bnd if len(groups[r][0])==3)
    dsu=DSU(vertices);ends={}
    for e in edges:
        flag=groups[e][0]
        a=root_of[flag[:1]];b=root_of[flag[1:]]
        ends[e]=(a,b);dsu.union(a,b)
    buckets=defaultdict(set)
    for v in vertices:buckets[dsu.find(v)].add(v)
    ordered=sorted(buckets.values(),key=lambda s:min(s))
    assert len(ordered)==3
    vcomp={v:i for i,vs in enumerate(ordered) for v in vs}
    ecomp={}
    for e,(a,b) in ends.items():
        assert vcomp[a]==vcomp[b]
        ecomp[e]=vcomp[a]
    fcomp={}
    for f in faces:
        flag=groups[f][0]
        es=[root_of[flag[:i]+flag[i+1:]] for i in range(3)]
        labels={ecomp[e] for e in es}
        assert len(labels)==1
        fcomp[f]=next(iter(labels))
    result=[]
    for cid,vs in enumerate(ordered):
        es=[e for e in edges if ecomp[e]==cid]
        fs=[f for f in faces if fcomp[f]==cid]
        result.append({"id":cid+1,"vertices":sorted(vs),"edges":es,"faces":fs,
                       "edge_ends":{e:ends[e] for e in es}})
    return result

def face_relations(faces,groups,root_of,chord_index):
    cols=[]
    for f in faces:
        flag=groups[f][0];col=defaultdict(int)
        for i in range(3):
            e=root_of[flag[:i]+flag[i+1:]]
            if e in chord_index:col[chord_index[e]]+=(-1)**i
        cols.append({i:v for i,v in col.items() if v})
    return cols

def sparse_matrix_from_columns(nrows,cols):
    entries={}
    for j,col in enumerate(cols):
        for i,v in col.items():
            if v:entries[(i,j)]=int(v)
    return sp.SparseMatrix(nrows,len(cols),entries)

def integer_left_kernel_coordinate_map(relation_matrix):
    # Kernel over Q of A^T is the rational dual of H1. Stage 430 proves
    # im(A) is primitive, so the integer image lattice below is exactly H1.
    null=relation_matrix.T.nullspace()
    assert len(null)==3,len(null)
    Y=sp.Matrix.vstack(*[v.T for v in null])
    denominator=1
    for x in Y:
        denominator=lcm(denominator,int(sp.denom(x)))
    Yint=Y*denominator
    H=hermite_normal_form(Yint)
    assert H.shape==(3,3),H.shape
    assert H.det()!=0
    coordinates=H.inv()*Yint
    assert all(x.q==1 for x in coordinates)
    C=sp.Matrix(coordinates)
    assert C*relation_matrix==sp.zeros(3,relation_matrix.cols)
    return C,H,denominator

def main():
    cert=json.loads(STAGE430.read_text())
    assert cert["status"]=="verified"
    assert cert["integral_homology"]["H1_free_rank"]==3
    assert cert["integral_homology"]["H1_torsion_invariant_factors"]==[]

    cells,closure=core.build_local_face_posets()
    flags=core.all_local_flags(cells,closure)
    groups,root_of=core.quotient_flags(flags)
    simplices,_=core.boundary_matrices(groups,root_of)
    vertices=sorted(simplices[0]);edges=sorted(simplices[1]);faces=sorted(simplices[2])
    global_ends={}
    for e in edges:
        flag=groups[e][0]
        global_ends[e]=(root_of[flag[:1]],root_of[flag[1:]])
    gchords,gcycles,gtree=graph_cycles(vertices,edges,global_ends)
    assert len(gchords)==673
    gindex={e:i for i,e in enumerate(gchords)}
    global_rel=face_relations(faces,groups,root_of,gindex)
    A=sparse_matrix_from_columns(len(gchords),global_rel)
    assert A.shape==(673,1248)
    C,H,denom=integer_left_kernel_coordinate_map(A)

    bnd=boundary_roots(groups)
    comps=boundary_components(groups,root_of,bnd)
    results=[]
    for comp in comps:
        chords,cycles,tree=graph_cycles(comp["vertices"],comp["edges"],comp["edge_ends"])
        cindex={e:i for i,e in enumerate(chords)}
        rel=face_relations(comp["faces"],groups,root_of,cindex)
        R=sparse_matrix_from_columns(len(chords),rel)
        source_rank=rank_q(R)
        assert len(chords)-source_rank==2,(comp["id"],len(chords),source_rank)
        source_smith=smith_normal_form(R,domain=ZZ)
        source_factors=[abs(int(source_smith[i,i])) for i in range(min(source_smith.rows,source_smith.cols)) if source_smith[i,i]!=0]
        assert len(source_factors)==source_rank,(comp["id"],source_factors,source_rank)
        source_torsion=[d for d in source_factors if d>1]
        assert not source_torsion,(comp["id"],source_torsion)
        # Push each source fundamental cycle into the global chord coordinates.
        columns=[]
        for chord in chords:
            edge_chain=cycles[chord]
            global_cycle={gindex[e]:coef for e,coef in edge_chain.items() if e in gindex}
            # Only global chord coefficients are quotient coordinates; tree-edge
            # coefficients are intentionally omitted by the fundamental-cycle basis.
            v=sp.zeros(673,1)
            for i,coef in global_cycle.items():v[i]=coef
            image=C*v
            assert all(x.q==1 for x in image)
            columns.append([int(x) for x in image])
        M=sp.Matrix(3,len(chords),lambda i,j:columns[j][i])
        assert M*R==sp.zeros(3,R.cols),(comp["id"],"source relations do not vanish")
        image_rank=M.rank()
        assert image_rank==1,(comp["id"],image_rank)
        image_basis=hermite_normal_form(M)
        assert image_basis.shape==(3,1),image_basis.shape
        primitive_image=[int(image_basis[i,0]) for i in range(3)]
        # Check image basis is generated by the displayed columns and that
        # every displayed column is an integral multiple of it.
        pivot=next(i for i,x in enumerate(primitive_image) if x)
        multiples=[]
        for j in range(M.cols):
            q=sp.Rational(M[pivot,j],primitive_image[pivot])
            assert q.q==1
            assert all(M[i,j]==q*primitive_image[i] for i in range(3))
            multiples.append(int(q))
        assert any(multiples)
        results.append({
          "boundary_component":comp["id"],
          "cells":{"vertices":len(comp["vertices"]),"edges":len(comp["edges"]),"faces":len(comp["faces"])},
          "source_presentation":{
            "generators":"fundamental graph cycles associated with chord edges, ordered by the deterministic spanning tree",
            "generator_count":len(chords),
            "relation_count":len(comp["faces"]),
            "relation_rank_over_Q":source_rank,
            "H1_rank":2,
            "integral_smith_nonzero_factors":source_factors,
            "integral_torsion_invariant_factors":source_torsion,
            "relations":"oriented boundaries of all 2-simplex occurrences, with repeated face coefficients accumulated"
          },
          "induced_map_matrix_columns":columns,
          "target_basis":"the integral H1(M;Z)=Z^3 coordinate basis constructed from the integer image lattice of a rational left-kernel basis; this basis is algorithmic, not peripheral-marked",
          "map_checks":{"all_source_face_relations_map_to_zero":True,"image_rank":image_rank,"image_lattice_basis":primitive_image,"generator_image_multipliers":multiples},
          "interpretation":"The exact integral induced map is represented on the complete source presentation. Its image is an infinite cyclic subgroup generated by image_lattice_basis."
        })
    payload={
      "stage":431,"status":"verified_integral_boundary_h1_maps_on_presentations",
      "source_stage430_workflow_run":cert["workflow_run"],
      "compact_core":{"H1":"Z^3","cycle_rank":673,"relation_matrix_shape":[673,1248],"dual_rational_basis_common_denominator":denom,"integer_target_coordinate_basis_matrix":[[int(H[i,j]) for j in range(3)] for i in range(3)]},
      "components":results,
      "method":"Use the exact rational left kernel of the core relation matrix, clear denominators, and compute the image lattice by column Hermite normal form. Since Stage 430 proves the relation lattice primitive, the resulting integer coordinate map identifies the quotient H1 with Z^3. For each boundary torus, include all integral fundamental graph cycles and verify that every triangle-boundary relation maps to zero.",
      "limitations":["The source maps are given on finite integral presentations, not yet as 3x2 matrices in explicitly chosen Z-bases of H1(T_i;Z).","The one-dimensional kernels have not yet been given primitive generators in geometric edge-cycle coordinates.","No meridian/longitude identification or matching of combinatorial boundary components with cusp labels is made.","The target Z^3 basis is algorithmic, not the Wirtinger meridian basis."],
      "verifier":"scripts/borromean_stage431_integral_boundary_h1_maps.py"
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print("Core H1 target coordinate basis constructed; H1 = Z^3")
    for x in results:
        print("Boundary component",x["boundary_component"],
              "source H1 rank",x["source_presentation"]["H1_rank"],
              "integral Smith factors",x["source_presentation"]["integral_smith_nonzero_factors"],
              "integral image rank",x["map_checks"]["image_rank"],
              "image generator",x["map_checks"]["image_lattice_basis"])
    print("All boundary relations vanish integrally — PASS")
    print("Stage 431: PASS")
    print("CERTIFICATE_JSON_BEGIN")
    print(json.dumps(payload,indent=2,sort_keys=True))
    print("CERTIFICATE_JSON_END")

if __name__=="__main__":main()
