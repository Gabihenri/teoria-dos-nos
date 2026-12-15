#!/usr/bin/env python3
"""Stage 422: certify all three ideal cusp links as oriented tori.

Reconstructs each cusp link directly from the face-pairing table, then checks
reciprocal side pairings, connectedness, orientability, Euler characteristic,
the chain identity d1*d2=0, and integral chain ranks over Q.
"""
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path

import borromean_strand_cusp_link as link

ROOT=Path(__file__).resolve().parents[1]
OUTPUT=ROOT/"certificados/borromean_stage422_all_cusp_tori.json"

class DSU:
    def __init__(self, items):
        self.parent={x:x for x in items}
    def find(self,x):
        if self.parent[x]!=x:
            self.parent[x]=self.find(self.parent[x])
        return self.parent[x]
    def union(self,a,b):
        a,b=self.find(a),self.find(b)
        if a!=b:self.parent[b]=a

def matrix_rank(matrix):
    if not matrix:return 0
    a=[[Fraction(x) for x in row] for row in matrix]
    m,n=len(a),len(a[0])
    rank=0
    for col in range(n):
        pivot=next((r for r in range(rank,m) if a[r][col]),None)
        if pivot is None:continue
        a[rank],a[pivot]=a[pivot],a[rank]
        p=a[rank][col]
        a[rank]=[x/p for x in a[rank]]
        for r in range(m):
            if r!=rank and a[r][col]:
                q=a[r][col]
                a[r]=[a[r][j]-q*a[rank][j] for j in range(n)]
        rank+=1
        if rank==m:break
    return rank

def main():
    entries,maps={},{}
    for t,row in enumerate(link.ROWS):
        for face,raw in zip(link.FACES,row):
            entries[(t,face)]=link.parse(raw)
            maps[(t,face)]=link.full_map(face,link.parse(raw)[1])

    ideal_vertices=[(t,v) for t in range(8) for v in range(4)]
    cusp_dsu=DSU(ideal_vertices)
    for (t,face),(u,_image) in entries.items():
        mp=maps[(t,face)]
        for v in map(int,face):
            cusp_dsu.union((t,v),(u,mp[v]))
    groups=defaultdict(list)
    for x in ideal_vertices:groups[cusp_dsu.find(x)].append(x)
    cusps=sorted((sorted(g) for g in groups.values()),key=lambda g:g[0])
    assert len(cusps)==3
    cusp_id={x:i for i,g in enumerate(cusps,1) for x in g}

    records=[]
    for cid,triangles in enumerate(cusps,1):
        tri_set=set(triangles)
        corners=[(t,v,w) for t,v in triangles for w in range(4) if w!=v]
        corner_dsu=DSU(corners)
        for (t,face),(u,_image) in entries.items():
            mp=maps[(t,face)]
            for v in map(int,face):
                if (t,v) not in tri_set:continue
                for w in map(int,face):
                    if w!=v:
                        corner_dsu.union((t,v,w),(u,mp[v],mp[w]))
        vertex_groups=defaultdict(list)
        for c in corners:vertex_groups[corner_dsu.find(c)].append(c)
        vertices=sorted(vertex_groups,key=lambda x:min(vertex_groups[x]))
        vertex_id={v:i for i,v in enumerate(vertices)}
        triangle_vertices={}
        for t,v in triangles:
            ordered=[corner_dsu.find((t,v,w)) for w in range(4) if w!=v]
            # Corner positions remain distinct in the abstract triangle even
            # when quotienting identifies vertices (degenerate cusp faces).
            triangle_vertices[(t,v)]=ordered

        side_partner={}
        for t,v in triangles:
            for w in range(4):
                if w==v:continue
                face="".join(str(x) for x in range(4) if x!=w)
                u,_=entries[(t,face)]
                mp=maps[(t,face)]
                side=(t,v,w)
                side_partner[side]=(u,mp[v],mp[w])
        for side,partner in side_partner.items():
            assert side_partner.get(partner)==side,(cid,side,partner,side_partner.get(partner))

        side_dsu=DSU(side_partner)
        for side,partner in side_partner.items():side_dsu.union(side,partner)
        edge_groups=defaultdict(list)
        for side in side_partner:edge_groups[side_dsu.find(side)].append(side)
        edge_orbits=sorted((tuple(sorted(g)) for g in edge_groups.values()),key=lambda g:g[0])
        assert all(len(g)==2 for g in edge_orbits),(cid,[g for g in edge_orbits if len(g)!=2])
        edge_id={side:i for i,g in enumerate(edge_orbits) for side in g}

        endpoints={}
        for i,orbit in enumerate(edge_orbits):
            t,v,w=orbit[0]
            z=[x for x in range(4) if x not in (v,w)]
            # Preserve endpoint incidences and their order: a quotient edge
            # may be a loop, so its two endpoints can be the same 0-cell.
            ends=tuple(corner_dsu.find((t,v,x)) for x in z)
            t2,v2,w2=orbit[1]
            z2=[x for x in range(4) if x not in (v2,w2)]
            ends2=tuple(corner_dsu.find((t2,v2,x)) for x in z2)
            assert set(ends)==set(ends2),(cid,orbit,ends,ends2)
            endpoints[i]=ends

        # Check connectedness of the 1-skeleton.
        adjacency=defaultdict(set)
        for a,b in endpoints.values():adjacency[a].add(b);adjacency[b].add(a)
        seen=set();stack=[vertices[0]]
        while stack:
            x=stack.pop()
            if x not in seen:
                seen.add(x);stack.extend(adjacency[x]-seen)
        connected=len(seen)==len(vertices)

        # Orient each quotient edge by the ordered endpoint incidences of
        # the first side occurrence in its orbit. This remains meaningful
        # when both endpoints are identified to the same quotient vertex.
        side_incidence={}
        for orbit in edge_orbits:
            side0,side1=orbit
            t0,v0,w0=side0
            canonical_pair=[x for x in range(4) if x not in (v0,w0)]
            for side in orbit:
                t,v,w=side
                labels=[x for x in range(4) if x!=v]
                k=labels.index(w)
                pair=[x for x in labels if x!=w]
                if side==side0:
                    direction=1
                else:
                    face="".join(str(x) for x in range(4) if x!=w)
                    u,_=entries[(t,face)]
                    mp=maps[(t,face)]
                    assert u==t0 and mp[v]==v0 and mp[w]==w0
                    mapped_pair=[mp[x] for x in pair]
                    direction=1 if mapped_pair==canonical_pair else -1
                side_incidence[side]=((-1)**k)*direction

        # Propagate triangle orientation signs so paired sides cancel.
        face_sign={}
        orientable=True
        for root in sorted(triangle_vertices):
            if root in face_sign:continue
            face_sign[root]=1
            stack=[root]
            while stack:
                tri=stack.pop()
                t,v=tri
                for w in range(4):
                    if w==v:continue
                    side=(t,v,w)
                    partner=side_partner[side]
                    other=(partner[0],partner[1])
                    required=-face_sign[tri]*side_incidence[side]*side_incidence[partner]
                    if other in face_sign:
                        if face_sign[other]!=required:orientable=False
                    else:
                        face_sign[other]=required
                        stack.append(other)
        assert len(face_sign)==len(triangles)

        # Build d1: C1 -> C0 and d2: C2 -> C1 in canonical edge orientations.
        nV,nE,nF=len(vertices),len(edge_orbits),len(triangles)
        d1=[[0]*nE for _ in range(nV)]
        for e,(a,b) in endpoints.items():
            ia,ib=vertex_id[a],vertex_id[b]
            d1[ia][e]-=1;d1[ib][e]+=1
        tri_order=sorted(triangles)
        d2=[[0]*nF for _ in range(nE)]
        for j,tri in enumerate(tri_order):
            t,v=tri
            ordered=local[tri]
            labels=[w for w in range(4) if w!=v]
            for w in labels:
                side=(t,v,w)
                e=edge_id[side]
                coeff=face_sign[tri]*side_incidence[side]
                d2[e][j]+=coeff
        chain_identity=True
        for row in d1:
            for j in range(nF):
                if sum(row[e]*d2[e][j] for e in range(nE))!=0:
                    chain_identity=False
        assert chain_identity,(cid,"d1*d2 != 0")

        chi=nV-nE+nF
        r1=matrix_rank(d1)
        r2=matrix_rank(d2)
        b0=nV-r1
        b1=nE-r1-r2
        b2=nF-r2
        assert connected and orientable and chi==0
        assert (b0,b1,b2)==(1,2,1),(cid,(b0,b1,b2),chi)
        records.append({
          "cusp_id":cid,
          "ideal_vertex_occurrences":[list(x) for x in triangles],
          "triangles":nF,"link_vertices":nV,"link_edges":nE,
          "euler_characteristic":chi,
          "connected":connected,"orientable":orientable,
          "side_pairings_reciprocal":True,
          "boundary_squared_zero":chain_identity,
          "ranks_over_Q":{"rank_d1":r1,"rank_d2":r2},
          "betti_numbers_over_Q":{"b0":b0,"b1":b1,"b2":b2},
          "classification":"closed_connected_orientable_surface_of_genus_one"
        })

    expected=[(2,6,4),(12,36,24),(2,6,4)]
    assert [(x["link_vertices"],x["link_edges"],x["triangles"]) for x in records]==expected
    assert all(x["classification"]=="closed_connected_orientable_surface_of_genus_one" for x in records)
    payload={
      "stage":422,
      "status":"all_three_ideal_cusp_links_certified_as_tori",
      "source":"scripts/borromean_strand_cusp_link.py",
      "method":"direct reconstruction from the 8-tetrahedron face-pairing table; no identification by vertex set",
      "cusp_records":records,
      "conclusion":"Each of the three ideal cusp links is a connected closed orientable genus-one surface, hence a torus. This certifies the topological type of each cusp link, not a meridian-longitude basis or its identification with the three diagrammatic Wirtinger components.",
      "limitations":[
        "No primitive meridian or preferred longitude cycles are constructed for cusp 1 or cusp 3.",
        "The already certified strand-cusp cycles remain attached to cusp 2, but this computation does not add their geometric identification with a named Wirtinger component.",
        "No based paths between cusp basepoints and the common diagrammatic Wirtinger basepoint are constructed.",
        "The algebraic candidate peripheral pairs from Stage 421 are not identified here with the geometric peripheral systems of the other cusps."
      ],
      "verifier":"scripts/borromean_stage422_all_cusp_tori.py"
    }
    OUTPUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    for x in records:
        print(f"Cusp {x['cusp_id']}: V/E/F={x['link_vertices']}/{x['link_edges']}/{x['triangles']}; chi={x['euler_characteristic']}; orientable={x['orientable']}; Betti={x['betti_numbers_over_Q']} — PASS")
    print("All three cusp links are closed connected orientable tori — PASS")
    print("Meridian/longitude markings on crossing-circle cusps: OPEN")
    print("Stage 422: PASS")

if __name__=="__main__":
    main()
