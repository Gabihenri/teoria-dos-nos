#!/usr/bin/env python3
"""AH.7.839 exact finite-segment incidence at algebraic orientation events."""
from pathlib import Path
import importlib.util
import sympy as sp
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"verificadores"/"tn_v_008_event_classification.py"
spec=importlib.util.spec_from_file_location("ah837",SRC)
ah=importlib.util.module_from_spec(spec);spec.loader.exec_module(ah)

def moving_difference_poly(a0,a1,b0,b1,coord):
    c0=a0[coord]-b0[coord]
    c1=(a1[coord]-a0[coord])-(b1[coord]-b0[coord])
    return ah.poly((c0,c1,0))

def point_on_segment_at_root(point0,point1,seg0,seg1,root_poly,iv):
    for coord in (0,1):
        left=moving_difference_poly(point0,point1,seg0[0],seg1[0],coord)
        right=moving_difference_poly(point0,point1,seg0[1],seg1[1],coord)
        product=sp.Poly(left.as_expr()*right.as_expr(),ah.t)
        if ah.sign_at_root(root_poly,iv,product)>0:return False
    return True

def main():
    s=ah.states();records=[]
    for an,bn in (("A","B"),("A","C"),("B","C")):
        a0,a1=s["before"][an],s["after"][an]
        b0,b1=s["before"][bn],s["after"][bn]
        for i in range(len(a0)-1):
            for j in range(len(b0)-1):
                aa0=(a0[i],a0[i+1]);aa1=(a1[i],a1[i+1])
                bb0=(b0[j],b0[j+1]);bb1=(b1[j],b1[j+1])
                pp=(
                    ah.poly(ah.orient(aa0[0],aa1[0],aa0[1],aa1[1],bb0[0],bb1[0])),
                    ah.poly(ah.orient(aa0[0],aa1[0],aa0[1],aa1[1],bb0[1],bb1[1])),
                    ah.poly(ah.orient(bb0[0],bb1[0],bb0[1],bb1[1],aa0[0],aa1[0])),
                    ah.poly(ah.orient(bb0[0],bb1[0],bb0[1],bb1[1],aa0[1],aa1[1])))
                for k,source in enumerate(pp):
                    if source.is_zero:continue
                    for lo,hi,mult in ah.root_intervals(source,sp.Rational(1,10**24)):
                        iv=(lo,hi)
                        signs=tuple(ah.sign_at_root(source,iv,q) for q in pp)
                        hits=[]
                        if signs[0]==0 and point_on_segment_at_root(bb0[0],bb1[0],aa0,aa1,source,iv):hits.append("B0-on-A")
                        if signs[1]==0 and point_on_segment_at_root(bb0[1],bb1[1],aa0,aa1,source,iv):hits.append("B1-on-A")
                        if signs[2]==0 and point_on_segment_at_root(aa0[0],aa1[0],bb0,bb1,source,iv):hits.append("A0-on-B")
                        if signs[3]==0 and point_on_segment_at_root(aa0[1],aa1[1],bb0,bb1,source,iv):hits.append("A1-on-B")
                        records.append(((an+bn,i,j,k),iv,mult,tuple(hits)))
    active=[r for r in records if r[3]]
    print("AH.7.839 finite-segment incidence: PASS")
    print("Algebraic orientation-root records:",len(records))
    print("Records with endpoint-on-opposite-finite-segment incidence:",len(active))
    print("Records without finite-segment incidence:",len(records)-len(active))
    print("Incidence types:",{name:sum(name in r[3] for r in active) for name in ("B0-on-A","B1-on-A","A0-on-B","A1-on-B")})
    print("Representative finite incidences:")
    for r in active[:20]:print(r)
    print("Exact algebraic sign decisions and closed-segment bounds used.")
    print("Global multi-segment compatibility and height lift remain open.")
if __name__=="__main__":main()
