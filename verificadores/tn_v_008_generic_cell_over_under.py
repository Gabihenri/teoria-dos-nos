#!/usr/bin/env python3
"""AH.7.888: exact over/under order at every generic crossing in every open cell."""
from pathlib import Path
import importlib.util
import sympy as sp
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/"verificadores"/"tn_v_008_unique_crossing_open_cell_census.py"
spec=importlib.util.spec_from_file_location("census",BASE); base=importlib.util.module_from_spec(spec); spec.loader.exec_module(base)
PAIRS=(("A","B"),("A","C"),("B","C"))
Z={"A":sp.Rational(2),"B":sp.Rational(1),"C":sp.Rational(0)}

def cross_data(P,Q,t):
    P=base.at_time(P[0],P[1],t) if False else P
    hits=[]
    for i,(a,b) in enumerate(zip(P,P[1:])):
        for j,(c,d) in enumerate(zip(Q,Q[1:])):
            u=base.sub(b,a); v=base.sub(d,c); w=base.sub(c,a); den=base.det(u,v)
            if den==0: continue
            r=sp.cancel(base.det(w,v)/den); s=sp.cancel(base.det(w,u)/den)
            if 0<r<1 and 0<s<1:
                point=base.add(a,base.scale(r,u))
                hits.append((tuple(sp.cancel(x) for x in point),i,j,sp.sign(den)))
    unique=[]
    for h in hits:
        if h[0] not in [x[0] for x in unique]: unique.append(h)
    return unique

def main():
    states=base.inv.states_on_common_disk()
    roots,_=base.audit.root_groups([
      base.inv.orient_poly(states["before"][L][i],states["after"][L][i],
        states["before"][L][i+1],states["after"][L][i+1],
        states["before"][R][j],states["after"][R][j])
      for L,R in PAIRS
      for i in range(len(states["before"][L])-1)
      for j in range(len(states["before"][R])-1)
    ] + [
      base.inv.orient_poly(states["before"][L][i],states["after"][L][i],
        states["before"][L][i+1],states["after"][L][i+1],
        states["before"][R][j+1],states["after"][R][j+1])
      for L,R in PAIRS
      for i in range(len(states["before"][L])-1)
      for j in range(len(states["before"][R])-1)
    ] + [
      base.inv.orient_poly(states["before"][R][j],states["after"][R][j],
        states["before"][R][j+1],states["after"][R][j+1],
        states["before"][L][i],states["after"][L][i])
      for L,R in PAIRS
      for i in range(len(states["before"][L])-1)
      for j in range(len(states["before"][R])-1)
    ] + [
      base.inv.orient_poly(states["before"][R][j],states["after"][R][j],
        states["before"][R][j+1],states["after"][R][j+1],
        states["before"][L][i+1],states["after"][L][i+1])
      for L,R in PAIRS
      for i in range(len(states["before"][L])-1)
      for j in range(len(states["before"][R])-1)
    ])
    cells=base.event_cells(roots)
    totals={pair:0 for pair in PAIRS}; orders={pair:set() for pair in PAIRS}
    for k,(_,__,t) in enumerate(cells):
        for L,R in PAIRS:
            P=base.at_time(states["before"][L],states["after"][L],t)
            Q=base.at_time(states["before"][R],states["after"][R],t)
            hits=cross_data(P,Q,t)
            assert len(hits)==1,(k,L,R,len(hits),hits)
            point,i,j,orientation=hits[0]
            delta=Z[L]-Z[R]
            assert delta!=0
            order="over" if delta>0 else "under"
            orders[(L,R)].add(order); totals[(L,R)]+=1
            print("CELL_CROSSING",k,L+R,"point",point,"segments",(i,j),"order",order,"oriented_det_sign",orientation)
    assert len(cells)==222
    assert all(len(v)==1 for v in orders.values())
    assert totals=={pair:222 for pair in PAIRS}
    print("AH.7.888 exact generic-cell over/under audit: PASS")
    print("Open cells:",len(cells),"crossing observations:",sum(totals.values()))
    print("Stable vertical orders:",{a+b:sorted(v) for (a,b),v in orders.items()})
    print("Vertical levels A=2, B=1, C=0; no equal-height pair.")
    print("This is a generic-cell over/under certificate only; algebraic event")
    print("instants and the full AH.854 audit remain separately scoped.")
if __name__=="__main__": main()
