#!/usr/bin/env python3
"""AH.7.671-C15: bipartite incidence graph invariants and joint 1-WL refinement."""
from pathlib import Path
import runpy
from collections import Counter, deque
from fractions import Fraction as F

ROOT=Path(__file__).resolve().parents[1]
d=runpy.run_path(str(ROOT/"verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
Q=d["Q"]; Tp,Sp=d["Tp"],d["Sp"]; vt,vs=d["vt"],d["vs"]

def canon_plane(p):
    n=tuple(F(x) for x in p[0]); c=Q(p[1],2)
    first=next(x for x in n if x)
    return tuple(x/first for x in n),c/first

def incident(x,p):
    return sum(F(p[0][i])*x[i] for i in range(4))==Q(p[1],2)

def build(planes,vertices):
    # Canonicalize and sort to make graph labels reproducible.
    ps=sorted({canon_plane(p) for p in planes})
    xs=sorted(tuple(F(v) for v in x) for x in vertices)
    # Keep the plane and vertex parts disjoint, even if their labels coincide.
    nodes=[("P",p) for p in ps]+[("V",x) for x in xs]
    adj={node:set() for node in nodes}
    for p in ps:
        pn=("P",p)
        for x in xs:
            if sum(p[0][i]*x[i] for i in range(4))==p[1]:
                vn=("V",x);adj[pn].add(vn);adj[vn].add(pn)
    return ps,xs,adj

def components(adj):
    unseen=set(adj);sizes=[]
    while unseen:
        start=unseen.pop();q=[start];size=1
        while q:
            u=q.pop()
            for v in adj[u]:
                if v in unseen:
                    unseen.remove(v);q.append(v);size+=1
        sizes.append(size)
    return sorted(sizes,reverse=True)

graphs={}
for name,planes,vertices in (("transported",Tp,vt),("standard",Sp,vs)):
    ps,xs,adj=build(planes,vertices)
    pd=Counter(len(adj[("P",p)]) for p in ps)
    vd=Counter(len(adj[("V",x)]) for x in xs)
    graphs[name]=(ps,xs,adj)
    print(name,"plane nodes:",len(ps),"vertex nodes:",len(xs),
          "incidence edges:",sum(k*v for k,v in pd.items()))
    print(name,"plane degree histogram:",dict(sorted(pd.items())))
    print(name,"vertex degree histogram:",dict(sorted(vd.items())))
    print(name,"connected component sizes:",components(adj))

# Joint color refinement: same signature-to-color dictionary is used for both graphs.
colors={}
for name,(_,_,adj) in graphs.items():
    for node in adj:
        colors[(name,node)]=("P",) if node[0]=="P" else ("V",)
def recolor(signatures):
    palette={sig:i for i,sig in enumerate(sorted(set(signatures.values()),key=repr))}
    return {key:palette[sig] for key,sig in signatures.items()}
colors=recolor(colors)
rounds=0
while rounds<200:
    sigs={}
    for name,(_,_,adj) in graphs.items():
        for node,neighbors in adj.items():
            sigs[(name,node)]=(colors[(name,node)],tuple(sorted(colors[(name,n)] for n in neighbors)))
    new=recolor(sigs);rounds+=1
    keys=list(colors)
    same_partition=all((colors[a]==colors[b])==(new[a]==new[b])
                       for i,a in enumerate(keys) for b in keys[i+1:])
    colors=new
    if same_partition:
        break
assert rounds<200,"1-WL refinement did not stabilize within 199 rounds"
print("joint 1-WL refinement rounds:",rounds)
for name,(ps,xs,adj) in graphs.items():
    hist=Counter(colors[(name,node)] for node in adj)
    print(name,"stable joint 1-WL color histogram:",dict(sorted(hist.items())))
    print(name,"stable color-class sizes:",dict(sorted(Counter(hist.values()).items())))
# A graph isomorphism must preserve node counts, degree histograms, component sizes,
# and every color-refinement histogram under this common refinement.
t=graphs["transported"];s=graphs["standard"]
assert len(t[0])==56 and len(t[1])==126
assert len(s[0])==36 and len(s[1])==155
assert sum(len(v) for v in t[2].values())//2==581
assert sum(len(v) for v in s[2].values())//2==768
th=Counter(colors[("transported",node)] for node in t[2])
sh=Counter(colors[("standard",node)] for node in s[2])
print("joint 1-WL histograms equal:",th==sh)
print("PASS: exact bipartite incidence graphs constructed; graph invariants and joint 1-WL signatures computed.")
print("Interpretation: unequal invariants would rule out isomorphism; equal 1-WL signatures alone would not prove isomorphism.")
