#!/usr/bin/env python3
"""Stage 423: construct primitive integral H1 bases on crossing-circle cusp tori.

Uses the same face-pairing reconstruction as Stage 422. For cusp links 1 and 3,
it builds a spanning tree, fundamental graph cycles, and the face-boundary
relation matrix. A unimodular maximal minor proves the quotient lattice is
free of rank two and identifies an explicit Z-basis.
"""
from collections import defaultdict
from itertools import combinations
import json
from pathlib import Path
import borromean_strand_cusp_link as link

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"certificados/borromean_stage423_integral_h1_bases.json"

class DSU:
    def __init__(self,items): self.p={x:x for x in items}
    def find(self,x):
        if self.p[x]!=x:self.p[x]=self.find(self.p[x])
        return self.p[x]
    def union(self,a,b):
        a,b=self.find(a),self.find(b)
        if a!=b:self.p[b]=a

def det(a):
    n=len(a)
    if n==0:return 1
    if n==1:return a[0][0]
    return sum(((-1)**j)*a[0][j]*det([row[:j]+row[j+1:] for row in a[1:]]) for j in range(n))

def rank_q(a):
    from fractions import Fraction
    if not a:return 0
    m,n=len(a),len(a[0]); x=[[Fraction(v) for v in row] for row in a]; r=0
    for j in range(n):
        p=next((i for i in range(r,m) if x[i][j]),None)
        if p is None:continue
        x[r],x[p]=x[p],x[r]; q=x[r][j]; x[r]=[v/q for v in x[r]]
        for i in range(m):
            if i!=r and x[i][j]:
                q=x[i][j]; x[i]=[x[i][k]-q*x[r][k] for k in range(n)]
        r+=1
        if r==m:break
    return r

def inverse_unimodular(a):
    n=len(a); d=det(a)
    assert d in (-1,1)
    cof=[]
    for i in range(n):
        row=[]
        for j in range(n):
            minor=[r[:j]+r[j+1:] for k,r in enumerate(a) if k!=i]
            row.append(((-1)**(i+j))*det(minor))
        cof.append(row)
    return [[cof[j][i]//d for j in range(n)] for i in range(n)]

def main():
    entries,maps={},{}
    for t,row in enumerate(link.ROWS):
        for face,raw in zip(link.FACES,row):
            u,image=link.parse(raw); entries[(t,face)]=(u,image)
            maps[(t,face)]=link.full_map(face,image)
    allverts=[(t,v) for t in range(8) for v in range(4)]
    dsu=DSU(allverts)
    for (t,face),(u,_im) in entries.items():
        mp=maps[(t,face)]
        for v in map(int,face):dsu.union((t,v),(u,mp[v]))
    groups=defaultdict(list)
    for x in allverts:groups[dsu.find(x)].append(x)
    cusps=sorted((sorted(g) for g in groups.values()),key=lambda g:g[0])
    assert len(cusps)==3
    outputs=[]
    for cid in (1,3):
        tris=cusps[cid-1]; tri_set=set(tris)
        corners=[(t,v,w) for t,v in tris for w in range(4) if w!=v]
        cd=DSU(corners)
        for (t,face),(u,_im) in entries.items():
            mp=maps[(t,face)]
            for v in map(int,face):
                if (t,v) in tri_set:
                    for w in map(int,face):
                        if w!=v:cd.union((t,v,w),(u,mp[v],mp[w]))
        verts=sorted({cd.find(x) for x in corners},key=lambda z:min(x for x in corners if cd.find(x)==z))
        vid={v:i for i,v in enumerate(verts)}
        sides={}
        for t,v in tris:
            for w in range(4):
                if w==v:continue
                face="".join(str(x) for x in range(4) if x!=w)
                u,_=entries[(t,face)]; mp=maps[(t,face)]
                sides[(t,v,w)]=(u,mp[v],mp[w])
        for s,p in sides.items():assert sides[p]==s
        sd=DSU(sides)
        for s,p in sides.items():sd.union(s,p)
        eg=defaultdict(list)
        for s in sides:eg[sd.find(s)].append(s)
        edge_orbits=sorted((tuple(sorted(g)) for g in eg.values()),key=lambda g:g[0])
        assert all(len(g)==2 for g in edge_orbits)
        eid={s:i for i,g in enumerate(edge_orbits) for s in g}
        ends={}
        for i,g in enumerate(edge_orbits):
            t,v,w=g[0]; z=[x for x in range(4) if x not in (v,w)]
            e=(cd.find((t,v,z[0])),cd.find((t,v,z[1])))
            t2,v2,w2=g[1]; z2=[x for x in range(4) if x not in (v2,w2)]
            e2=(cd.find((t2,v2,z2[0])),cd.find((t2,v2,z2[1])))
            assert set(e)==set(e2)
            ends[i]=e
        # Orient edge by its first side incidence; loop edges retain two ends.
        side_coeff={}
        for g in edge_orbits:
            s0,s1=g; t0,v0,w0=s0
            pair0=[x for x in range(4) if x not in (v0,w0)]
            for s in g:
                t,v,w=s; labels=[x for x in range(4) if x!=v]
                k=labels.index(w); pair=[x for x in labels if x!=w]
                if s==s0: direction=1
                else:
                    face="".join(str(x) for x in range(4) if x!=w)
                    mp=maps[(t,face)]
                    assert entries[(t,face)][0]==t0 and mp[v]==v0 and mp[w]==w0
                    direction=1 if [mp[x] for x in pair]==pair0 else -1
                side_coeff[s]=((-1)**k)*direction
        # Propagate compatible triangle orientations.
        signs={}
        for root in sorted(tris):
            if root in signs:continue
            signs[root]=1; stack=[root]
            while stack:
                t,v=stack.pop()
                for w in range(4):
                    if w==v:continue
                    s=(t,v,w); p=sides[s]; other=(p[0],p[1])
                    req=-signs[(t,v)]*side_coeff[s]*side_coeff[p]
                    if other in signs:assert signs[other]==req
                    else:signs[other]=req;stack.append(other)
        # Spanning tree of the 1-skeleton; edge orientation is ends[e][0]->ends[e][1].
        adj=defaultdict(list)
        for e,(a,b) in ends.items():
            adj[a].append((b,e,1));adj[b].append((a,e,-1))
        root=verts[0]; parent={root:None}; pedge={}; q=[root]
        for a in q:
            for b,e,sgn in sorted(adj[a],key=lambda z:(z[0],z[1])):
                if b not in parent:
                    parent[b]=a;pedge[b]=(e,sgn);q.append(b)
        assert len(parent)==len(verts)
        tree={e for e,_ in pedge.values()}
        chords=[e for e in range(len(edge_orbits)) if e not in tree]
        # Path from x to root, expressed in oriented edge coordinates.
        def path_to_root(x):
            out=[]
            while x!=root:
                p=parent[x];e,sgn=pedge[x]
                # pedge sign is orientation parent -> child.
                out.append((e,-sgn))
                x=p
            return out
        def fundamental_cycle(e):
            a,b=ends[e]
            # chord a->b, followed by tree path b->a.
            out={e:1}
            for ee,sgn in path_to_root(b):out[ee]=out.get(ee,0)+sgn
            for ee,sgn in reversed(path_to_root(a)):out[ee]=out.get(ee,0)-sgn
            return [out.get(k,0) for k in range(len(edge_orbits))]
        cycles={e:fundamental_cycle(e) for e in chords}
        # Boundary matrix columns: one oriented triangle boundary per 2-cell.
        d2=[[0 for _ in tris] for _ in edge_orbits]
        for j,(t,v) in enumerate(sorted(tris)):
            labels=[w for w in range(4) if w!=v]
            for w in labels:
                e=eid[(t,v,w)]
                d2[e][j]+=signs[(t,v)]*side_coeff[(t,v,w)]
        # Fundamental-cycle coordinates are exactly the chord-edge coordinates.
        rel=[[d2[e][j] for j in range(len(tris))] for e in chords]
        for j in range(len(tris)):
            for e in range(len(edge_orbits)):
                reconstructed=sum(cycles[ch][e]*rel[k][j] for k,ch in enumerate(chords))
                assert reconstructed==d2[e][j],(cid,j,e,reconstructed,d2[e][j])
        r=rank_q(rel); assert r==3,(cid,r,rel)
        chosen=None
        for rows in combinations(range(len(chords)),r):
            for cols in combinations(range(len(tris)),r):
                minor=[[rel[i][j] for j in cols] for i in rows]
                if abs(det(minor))==1:
                    chosen=(rows,cols,minor);break
            if chosen:break
        assert chosen is not None,(cid,rel)
        rows,cols,minor=chosen
        inv=inverse_unimodular(minor)
        free=[i for i in range(len(chords)) if i not in rows]
        # Every omitted face relation is an integral combination of selected
        # relations; check equality in all chord coordinates, not just pivots.
        selected_vectors=[[rel[i][j] for i in range(len(chords))] for j in cols]
        for j in range(len(tris)):
            if j in cols:continue
            coeff=[sum(inv[a][b]*rel[rows[b]][j] for b in range(r)) for a in range(r)]
            reconstructed=[sum(coeff[a]*selected_vectors[a][k] for a in range(r)) for k in range(len(chords))]
            assert reconstructed==[rel[k][j] for k in range(len(chords))]
        basis=[]
        for i in free:
            chord=chords[i]
            basis.append({
              "name":f"h{len(basis)+1}",
              "representative_chord_edge":chord,
              "cycle_edge_coefficients":[[e,c] for e,c in enumerate(cycles[chord]) if c],
              "primitive":True
            })
        outputs.append({
          "cusp_id":cid,"V":len(verts),"E":len(edge_orbits),"F":len(tris),
          "graph_cycle_rank":len(chords),"face_relation_rank_over_Q":r,
          "unimodular_minor":{"chord_rows":[chords[i] for i in rows],"face_columns":[list(sorted(tris)[j] for j in cols)][0],"determinant":det(minor)},
          "free_chord_edges":[chords[i] for i in free],
          "edge_dictionary":[
            {"edge_id":e,"representative_side":list(edge_orbits[e][0]),
             "paired_side":list(edge_orbits[e][1]),
             "oriented_endpoint_classes":[list(ends[e][0]),list(ends[e][1])]}
            for e in range(len(edge_orbits))
          ],
          "integral_graph_cycle_relation_matrix":{
            "rows_are_chord_edges":[chords[i] for i in range(len(chords))],
            "columns_are_triangle_occurrences":[list(x) for x in sorted(tris)],
            "entries":rel
          },
          "integral_h1_basis":basis,
          "checks":{
            "spanning_tree_connected":True,
            "fundamental_cycles_integral":True,
            "face_relations_reconstructed_exactly":True,
            "relation_rank_is_three":True,
            "unimodular_minor_abs_det_one":True,
            "all_remaining_relations_integral_combinations":True,
            "quotient_is_free_Z2":True
          },
          "conclusion":"The quotient of the integral graph cycle lattice by the face-boundary lattice is Z^2; the two listed fundamental cycles form a primitive integral basis of H1 of this cusp torus."
        })
    payload={
      "stage":423,
      "status":"primitive_integral_h1_bases_constructed_for_crossing_circle_cusps",
      "method":"spanning-tree fundamental cycle basis plus exact integral face-relation lattice; a maximal minor of determinant ±1 certifies no torsion and gives an explicit Z-basis",
      "cusp_results":outputs,
      "scope_note":"This stage constructs bases for cusp links 1 and 3. The strand cusp 2 already has geometric meridian/longitude cycles in the earlier peripheral certificate; this stage does not reidentify it.",
      "limitations":[
        "The two basis cycles are topological homology generators, not yet identified as meridian and longitude.",
        "No slope or peripheral marking is inferred from a bare H1 basis.",
        "The geometric identification of cusp 1 and cusp 3 with named crossing-circle components and their diagrammatic Wirtinger generators remains open."
      ],
      "verifier":"scripts/borromean_stage423_integral_h1_bases.py"
    }
    OUT.write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    for x in outputs:
        print(f"Cusp {x['cusp_id']}: cycle rank={x['graph_cycle_rank']}, relation rank={x['face_relation_rank_over_Q']}, minor det={x['unimodular_minor']['determinant']}, H1=Z^2 — PASS")
        print("Unimodular minor:",x["unimodular_minor"])
        print("Edge dictionary:",x["edge_dictionary"])
        print("Relation matrix:",x["integral_graph_cycle_relation_matrix"])
        for b in x["integral_h1_basis"]:print(b["name"],b["cycle_edge_coefficients"])
    print("Stage 423: PASS")

if __name__=="__main__":main()
