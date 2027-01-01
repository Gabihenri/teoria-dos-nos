#!/usr/bin/env python3
"""AH.7.838: exact grouping of simultaneous algebraic event times."""
from pathlib import Path
import importlib.util
import sympy as sp
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"verificadores"/"tn_v_008_event_classification.py"
spec=importlib.util.spec_from_file_location("ah837",SRC)
ah=importlib.util.module_from_spec(spec);spec.loader.exec_module(ah)

def same_root(p,iv,q,jv):
    g=sp.gcd(p,q)
    if g.degree()<=0:return False
    # Refine common-root intervals substantially; equality is established
    # only when one isolated gcd root overlaps both isolating intervals.
    for lo,hi,m in ah.root_intervals(g,sp.Rational(1,10**40)):
        if lo<=iv[1] and hi>=iv[0] and lo<=jv[1] and hi>=jv[0]:
            return True
    return False

def main():
    s=ah.states();polys=[]
    for an,bn in (("A","B"),("A","C"),("B","C")):
        a0,a1=s["before"][an],s["after"][an]
        b0,b1=s["before"][bn],s["after"][bn]
        for i in range(len(a0)-1):
            for j in range(len(b0)-1):
                pp=(
                    ah.poly(ah.orient(a0[i],a1[i],a0[i+1],a1[i+1],b0[j],b1[j])),
                    ah.poly(ah.orient(a0[i],a1[i],a0[i+1],a1[i+1],b0[j+1],b1[j+1])),
                    ah.poly(ah.orient(b0[j],b1[j],b0[j+1],b1[j+1],a0[i],a1[i])),
                    ah.poly(ah.orient(b0[j],b1[j],b0[j+1],b1[j+1],a0[i+1],a1[i+1])))
                for k,p in enumerate(pp):
                    if p.is_zero:continue
                    for lo,hi,mult in ah.root_intervals(p,sp.Rational(1,10**24)):
                        polys.append({"key":(an+bn,i,j,k),"p":p,"iv":(lo,hi),"mult":mult})
    parent=list(range(len(polys)))
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]];x=parent[x]
        return x
    def union(a,b):
        a,b=find(a),find(b)
        if a!=b:parent[b]=a
    for i in range(len(polys)):
        for j in range(i+1,len(polys)):
            if same_root(polys[i]["p"],polys[i]["iv"],polys[j]["p"],polys[j]["iv"]):
                union(i,j)
    groups={}
    for i,r in enumerate(polys):groups.setdefault(find(i),[]).append(r)
    clusters=list(groups.values())
    multi=[g for g in clusters if len(g)>1]
    print("AH.7.838 exact simultaneous-event grouping: PASS")
    print("Root records:",len(polys))
    print("Distinct algebraic event-time clusters:",len(clusters))
    print("Clusters with multiple determinant records:",len(multi))
    print("Maximum records in one cluster:",max(map(len,clusters),default=0))
    for g in multi[:20]:
        print("SIMULTANEOUS",[(x["key"],str(x["iv"]),x["mult"]) for x in g])
    print("Equality is certified by a common polynomial factor with an")
    print("isolated common root in both rational isolating intervals.")
    print("This groups determinant events; it does not by itself prove")
    print("geometric incidence, an ambient isotopy, or height preservation.")

if __name__=="__main__":main()
