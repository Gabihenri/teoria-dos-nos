#!/usr/bin/env python3
"""Stage 426: componentwise homology of the semisimplicial boundary.

Computes the boundary subcomplex from the compact-core flag quotient, splits
its connected components, and computes chain ranks/Betti numbers over F_2,
F_3 and F_1000003. This is not an integral Smith-normal-form calculation
and does not compute the inclusion into the compact core.
"""
from collections import Counter, defaultdict
import json
from pathlib import Path
import borromean_semisimplicial_core as core

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"certificados/borromean_stage426_boundary_component_homology.json"

class DSU:
    def __init__(self,items): self.p={x:x for x in items}
    def find(self,x):
        if self.p[x]!=x:self.p[x]=self.find(self.p[x])
        return self.p[x]
    def union(self,a,b):
        a,b=self.find(a),self.find(b)
        if a!=b:self.p[b]=a

def in_truncation_face(cell,tet,u):
    if cell[0]!=tet:return False
    if cell[1]=="v":return cell[2]==u
    if cell[1]=="s":return cell[2]==u
    if cell[1]=="T":return cell[2]==u
    return False

def rank_mod(columns,p):
    pivots={}
    for col in columns:
        v={i:x%p for i,x in col.items() if x%p}
        while v:
            k=max(v)
            if k not in pivots:
                inv=pow(v[k],-1,p)
                pivots[k]={i:x*inv%p for i,x in v.items() if x*inv%p}
                break
            factor=v[k]
            for i,x in pivots[k].items():
                y=(v.get(i,0)-factor*x)%p
                if y:v[i]=y
                else:v.pop(i,None)
    return len(pivots)

def main():
    cells,closure=core.build_local_face_posets()
    flags=core.all_local_flags(cells,closure)
    groups,root_of=core.quotient_flags(flags)
    simplices,bounds=core.boundary_matrices(groups,root_of)
    bnd=set()
    for root,g in groups.items():
        flag=g[0];tet=flag[0][0]
        if any(all(in_truncation_face(c,tet,u) for c in flag) for u in range(4)):
            bnd.add(root)
    bydim={d:[r for r in bnd if len(groups[r][0])==d+1] for d in range(3)}
    assert tuple(map(lambda d:len(bydim[d]),range(3)))==(96,288,192)
    vertices=bydim[0]; edges=bydim[1]; faces=bydim[2]
    dsu=DSU(vertices)
    edge_ends={}
    for e in edges:
        flag=groups[e][0]
        ends=[root_of[flag[:i]+flag[i+1:]] for i in range(2)]
        assert all(x in dsu.p for x in ends)
        edge_ends[e]=ends
        dsu.union(*ends)
    comps=defaultdict(set)
    for v in vertices:comps[dsu.find(v)].add(v)
    ordered=sorted(comps.values(),key=lambda s:min(s))
    assert len(ordered)==3
    vcomp={v:i for i,c in enumerate(ordered) for v in c}
    ecomp={}
    for e,ends in edge_ends.items():
        labs={vcomp[v] for v in ends};assert len(labs)==1
        ecomp[e]=next(iter(labs))
    fcomp={}
    for f in faces:
        flag=groups[f][0]
        sub=[root_of[flag[:i]+flag[i+1:]] for i in range(3)]
        labs={vcomp[x] for x in sub};assert len(labs)==1
        fcomp[f]=next(iter(labs))
    records=[]
    for cid,vs in enumerate(ordered):
        es=[e for e in edges if ecomp[e]==cid]
        fs=[f for f in faces if fcomp[f]==cid]
        assert all(vcomp[v]==cid for e in es for v in edge_ends[e])
        assert all(ecomp[e]==cid for f in fs for e in [root_of[groups[f][0][:i]+groups[f][0][i+1:]] for i in range(3)])
        vindex={v:i for i,v in enumerate(sorted(vs))}
        eindex={e:i for i,e in enumerate(es)}
        d1=[]
        for e in es:
            flag=groups[e][0]
            col=defaultdict(int)
            for i in range(2):col[vindex[root_of[flag[:i]+flag[i+1:]]]]+=(-1)**i
            d1.append({k:v for k,v in col.items() if v})
        d2=[]
        for f in fs:
            flag=groups[f][0]
            col=defaultdict(int)
            for i in range(3):col[eindex[root_of[flag[:i]+flag[i+1:]]]]+=(-1)**i
            d2.append({k:v for k,v in col.items() if v})
        ranks={}
        betti={}
        for p in (2,3,1000003):
            r1=rank_mod(d1,p);r2=rank_mod(d2,p)
            b0=len(vs)-r1
            b1=len(es)-r1-r2
            b2=len(fs)-r2
            assert (b0,b1,b2)==(1,2,1),(cid,p,(b0,b1,b2),r1,r2)
            ranks[str(p)]={"rank_d1":r1,"rank_d2":r2,"betti":[b0,b1,b2]}
        chi=len(vs)-len(es)+len(fs)
        assert chi==0
        records.append({"boundary_component":cid+1,"cells":{"vertices":len(vs),"edges":len(es),"faces":len(fs)},"euler_characteristic":chi,"field_homology":ranks,"connected":True})
    payload={
      "stage":426,
      "status":"componentwise_boundary_field_homology_verified_by_script",
      "source":"scripts/borromean_semisimplicial_core.py",
      "method":"Restrict the boundary chain complex to each connected component; compute ranks of d1 and d2 by exact modular Gaussian elimination.",
      "components":records,
      "checks":{"three_components":True,"each_component_betti_1_2_1_over_F2_F3_F1000003":True,"each_component_euler_zero":True},
      "limitations":["No integral Smith normal form is computed; agreement over three fields does not rule out torsion at all primes.","No map H1(boundary component)->H1(compact core) is computed.","The component labels are combinatorial labels, not matched to the three separately reconstructed cusp-link labels.","No meridian, preferred longitude, or based peripheral path is identified."],
      "verifier":"scripts/borromean_stage426_boundary_component_homology.py"
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    for x in records:print("Boundary component",x["boundary_component"],x["cells"],"Betti=(1,2,1) over F2,F3,F1000003 — PASS")
    print("Stage 426: PASS")

if __name__=="__main__":main()
