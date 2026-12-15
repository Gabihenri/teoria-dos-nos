#!/usr/bin/env python3
"""Stage 430: integral H1 of the compact semisimplicial core via Smith form."""
from collections import defaultdict
import json
from pathlib import Path
from sympy import SparseMatrix
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
import borromean_semisimplicial_core as core

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"certificados/borromean_stage430_integral_core_h1_smith.json"

class DSU:
    def __init__(self,items):self.p={x:x for x in items}
    def find(self,x):
        if self.p[x]!=x:self.p[x]=self.find(self.p[x])
        return self.p[x]
    def union(self,a,b):
        a,b=self.find(a),self.find(b)
        if a!=b:self.p[b]=a

def graph_cycle_data(vertices,edges,ends):
    dsu=DSU(vertices);tree=[]
    for e in edges:
        a,b=ends[e]
        if dsu.find(a)!=dsu.find(b):
            dsu.union(a,b);tree.append(e)
    assert len(tree)==len(vertices)-1
    adj=defaultdict(list)
    for e in tree:
        a,b=ends[e]
        adj[a].append((b,e,1));adj[b].append((a,e,-1))
    chords=[e for e in edges if e not in set(tree)]
    cycles={}
    for chord in chords:
        a,b=ends[chord]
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
        cycles[chord]=chain
    return chords,cycles,tree

def modular_rank(columns,p):
    pivots={}
    for col in columns:
        v={i:x%p for i,x in col.items() if x%p}
        while v:
            k=max(v)
            if k not in pivots:
                inv=pow(v[k],-1,p)
                pivots[k]={i:x*inv%p for i,x in v.items() if x*inv%p}
                break
            a=v[k]
            for i,x in pivots[k].items():
                z=(v.get(i,0)-a*x)%p
                if z:v[i]=z
                else:v.pop(i,None)
    return len(pivots)

def main():
    cells,closure=core.build_local_face_posets()
    flags=core.all_local_flags(cells,closure)
    groups,root_of=core.quotient_flags(flags)
    simplices,bounds=core.boundary_matrices(groups,root_of)
    vertices=sorted(simplices[0]);edges=sorted(simplices[1]);faces=sorted(simplices[2])
    ends={}
    for e in edges:
        flag=groups[e][0]
        ends[e]=(root_of[flag[:1]],root_of[flag[1:]])
    chords,cycles,tree=graph_cycle_data(vertices,edges,ends)
    chord_index={e:i for i,e in enumerate(chords)}
    assert len(chords)==len(edges)-len(vertices)+1==673
    columns=[]
    sparse_entries={}
    for j,f in enumerate(faces):
        flag=groups[f][0]
        col=defaultdict(int)
        for i in range(3):
            e=root_of[flag[:i]+flag[i+1:]]
            if e in chord_index:
                col[chord_index[e]]+=(-1)**i
        col={k:v for k,v in col.items() if v}
        columns.append(col)
        for i,v in col.items():
            sparse_entries[(i,j)]=v
    # Verify each 2-cell boundary is a cycle in the original 1-skeleton.
    for j,f in enumerate(faces):
        chain=defaultdict(int)
        flag=groups[f][0]
        for i in range(3):
            e=root_of[flag[:i]+flag[i+1:]]
            chain[e]+=(-1)**i
        for v in vertices:
            total=0
            for e,c in chain.items():
                a,b=ends[e]
                if a==v:total-=c
                if b==v:total+=c
            assert total==0,(j,v,dict(chain))
    matrix=SparseMatrix(len(chords),len(faces),sparse_entries)
    assert matrix.shape==(673,1248)
    ranks={p:modular_rank(columns,p) for p in (2,3,1000003)}
    assert ranks=={2:670,3:670,1000003:670},ranks
    diagonal=smith_normal_form(matrix,domain=ZZ)
    diag=[abs(int(diagonal[i,i])) for i in range(min(diagonal.rows,diagonal.cols)) if diagonal[i,i]!=0]
    rank=len(diag)
    torsion=[d for d in diag if d>1]
    assert rank==670,(rank,len(diag))
    assert len(torsion)==0,("nontrivial torsion factors",torsion[:30])
    payload={
      "stage":430,"status":"integral_H1_smith_form_computed",
      "compact_core_chain_counts":{"C0":len(vertices),"C1":len(edges),"C2":len(faces),"C3":len(simplices[3])},
      "graph_cycle_rank":len(chords),
      "cycle_relation_matrix_shape":list(matrix.shape),
      "smith_nonzero_diagonal_count":rank,
      "smith_nonunit_invariant_factors":torsion,
      "smith_diagonal_nonzero_factors":diag,
      "modular_cross_checks":{str(p):r for p,r in ranks.items()},
      "integral_homology":{"H1_free_rank":len(chords)-rank,"H1_torsion_invariant_factors":torsion,"conclusion":"H1(M;Z) is free abelian of rank 3."},
      "method":"Project integral 2-simplex boundaries to fundamental-cycle coordinates relative to a deterministic spanning tree of the 1-skeleton; compute exact Smith normal form of the resulting 673x1248 integer relation matrix.",
      "limitations":["This computes H1 of the compact core, not yet the integral maps from the boundary tori.","No peripheral meridian/longitude basis or geometric cusp-label matching is identified.","Smith factors certify H1 torsion only for this chain model; no higher homology or cup products are computed."],
      "verifier":"scripts/borromean_stage430_integral_core_h1_smith.py"
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print("Core chain counts:",payload["compact_core_chain_counts"])
    print("Graph cycle rank:",len(chords))
    print("Relation matrix:",matrix.shape)
    print("Smith nonzero diagonal count:",rank)
    print("Nonunit invariant factors:",torsion)
    print("Modular ranks:",ranks)
    print("H1(M;Z) = Z^3 — PASS")
    print("Stage 430: PASS")

if __name__=="__main__":main()
