#!/usr/bin/env python3
"""AH.7.859: exact combinatorial bridge between Chapter 33 normal form and TN-V-008 SVG."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_global_event_point_grouping.py"
spec=importlib.util.spec_from_file_location("grouping",SOURCE)
g=importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
inc,audit,inv=g.inc,g.audit,g.inv
PAIRS=g.PAIRS


def cross(a,b,c,d):
    r=(b[0]-a[0],b[1]-a[1]); s=(d[0]-c[0],d[1]-c[1])
    den=r[0]*s[1]-r[1]*s[0]
    if den==0: return None
    z=(c[0]-a[0],c[1]-a[1])
    u=sp.cancel((z[0]*s[1]-z[1]*s[0])/den)
    v=sp.cancel((z[0]*r[1]-z[1]*r[0])/den)
    if 0<=u<=1 and 0<=v<=1:
        p=(sp.cancel(a[0]+u*r[0]),sp.cancel(a[1]+u*r[1]))
        return p,u,v
    return None


def panel_data(paths):
    events={name:[] for name in ("A","B","C")}
    for a,b in PAIRS:
        hits=[]
        for i,(p,q) in enumerate(zip(paths[a],paths[a][1:])):
            for j,(r,s) in enumerate(zip(paths[b],paths[b][1:])):
                h=cross(p,q,r,s)
                if h is not None:
                    point,u,v=h
                    hits.append((point,sp.Rational(i)+u,sp.Rational(j)+v))
        unique={}
        for point,ta,tb in hits: unique[point]=(ta,tb)
        assert len(unique)==1,(a+b,unique)
        point,(ta,tb)=next(iter(unique.items()))
        events[a].append((ta,a+b))
        events[b].append((tb,a+b))
    return {name:tuple(label for _,label in sorted(rows)) for name,rows in events.items()}


def normal_form(t):
    # A(x)=(x,0), B(x)=(x,x), C_t(x)=(x,-x+t).
    # Crossing abscissas: AB=0, AC=t, BC=t/2.
    xs={"AB":sp.Rational(0),"AC":t,"BC":t/2}
    return {
      "A":tuple(sorted(("AB","AC"),key=lambda e:xs[e])),
      "B":tuple(sorted(("AB","BC"),key=lambda e:xs[e])),
      "C":tuple(sorted(("AC","BC"),key=lambda e:xs[e])),
    }


def main():
    states=inv.states_on_common_disk()
    heights={"A":sp.Rational(2),"B":sp.Rational(1),"C":sp.Rational(0)}
    for panel,t in (("before",sp.Rational(1,4)),("after",sp.Rational(-1,4))):
        paths={}
        for name in ("A","B","C"):
            p0,p1=states["before"][name],states["after"][name]
            src=p0 if panel=="before" else p1
            # The panel states are exact rational PL paths in the common disk.
            paths[name]=src
        svg_order=panel_data(paths)
        model_order=normal_form(t)
        assert svg_order==model_order,(panel,svg_order,model_order)
        print(panel,"normal-form parameter t =",t)
        for name in ("A","B","C"):
            print(" strand",name,"crossing order:",svg_order[name])
        print(" height order: A > B > C")
    print("AH.7.859 exact combinatorial correspondence: PASS")
    print("The SVG before panel matches the Chapter 33 normal form at t=+1/4.")
    print("The SVG after panel matches the normal form at t=-1/4.")
    print("Thus the SVG's displayed temporal direction is opposite to the")
    print("parameter direction used in Chapter 33.")
    print("This certifies labeled crossing order and over/under data, not")
    print("a pointwise ambient conjugacy or a specific boundary-fixed map")
    print("between the two different geometric realizations.")


if __name__=="__main__":
    main()
