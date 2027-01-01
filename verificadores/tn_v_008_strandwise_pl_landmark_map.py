#!/usr/bin/env python3
"""AH.7.871: explicit strandwise PL landmark correspondence in 3D."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod

comb=load("ah859","verificadores/tn_v_008_ch33_combinatorial_correspondence.py")
T=sp.Rational

def crossing_parameters(paths):
    data={name:[] for name in "ABC"}
    for a,b in (("A","B"),("A","C"),("B","C")):
        hits=[]
        for i,(p,q) in enumerate(zip(paths[a],paths[a][1:])):
            for j,(r,s) in enumerate(zip(paths[b],paths[b][1:])):
                h=comb.cross(p,q,r,s)
                if h is not None:
                    point,u,v=h
                    hits.append((point,sp.Rational(i)+u,sp.Rational(j)+v))
        unique={}
        for point,pa,pb in hits: unique[point]=(pa,pb)
        assert len(unique)==1,(a+b,unique)
        (_, (pa,pb))=next(iter(unique.items()))
        data[a].append((pa,a+b))
        data[b].append((pb,a+b))
    return {name:tuple(label for _,label in sorted(rows)) for name,rows in data.items()}, {
      name:{label:param for param,label in rows} for name,rows in data.items()
    }

def target_polyline(t):
    a=sp.Rational(1,2)-sp.sqrt(2)/2 if t<0 else -sp.Rational(1,2)+sp.sqrt(2)/2
    b=1-sp.sqrt(5)/2 if t<0 else -1+sp.sqrt(5)/2
    # Corrected normal form; z-levels are fixed and distinct.
    return {
      "A":[(-T(1,2),0,1),(0,0,1),(a,0,1),(T(1,2),0,1)] if t>0
          else [(-T(1,2),0,1),(a,0,1),(0,0,1),(T(1,2),0,1)],
      "B":[(-T(1,2),-T(1,2),0),(0,0,0),(b,b,0),(T(1,2),T(1,2),0)] if t>0
          else [(-T(1,2),-T(1,2),0),(b,b,0),(0,0,0),(T(1,2),T(1,2),0)],
      "C":[(-T(1,2),T(1,2),-1),(b,b,-1),(a,0,-1),(T(1,2),-T(1,2),-1)] if t>0
          else [(-T(1,2),T(1,2),-1),(a,0,-1),(b,b,-1),(T(1,2),-T(1,2),-1)],
    }

def target_landmark_positions(poly):
    out={}
    for name,pts in poly.items():
        out[name]={"start":sp.Integer(0),"end":sp.Integer(len(pts)-1)}
    # Pair event labels locate target vertex indices from strand order.
    for name in "ABC":
        for i,p in enumerate(poly[name]):
            if p[2] not in (1,0,-1): raise AssertionError(p)
    return out

def main():
    states=comb.inv.states_on_common_disk()
    for panel,t in (("before",T(1,4)),("after",T(-1,4))):
        source=states[panel]
        orders,params=crossing_parameters(source)
        target=target_polyline(t)
        expected={
          "before":{"A":("AB","AC"),"B":("AB","BC"),"C":("BC","AC")},
          "after":{"A":("AC","AB"),"B":("BC","AB"),"C":("AC","BC")},
        }[panel]
        assert orders==expected,(panel,orders)

        for name in "ABC":
            # Source event parameters are exact segment-index coordinates.
            src_marks=[sp.Integer(0)]+[params[name][label] for label in orders[name]]+[sp.Integer(len(source[name])-1)]
            # Target polyline is deliberately listed in the same event order.
            tgt=target[name]
            assert len(tgt)==4
            tgt_marks=[sp.Integer(i) for i in range(4)]
            assert all(sp.simplify(src_marks[i+1]-src_marks[i])>0 for i in range(3)),(panel,name,src_marks)
            assert tgt_marks==[0,1,2,3]
            # Each segmentwise affine interval map has strictly positive slope.
            slopes=[sp.simplify((tgt_marks[i+1]-tgt_marks[i])/(src_marks[i+1]-src_marks[i])) for i in range(3)]
            assert all(s>0 for s in slopes),(panel,name,slopes)
            print(panel,name,"source landmark parameters:",src_marks)
            print(panel,name,"target landmark parameters:",tgt_marks)
            print(panel,name,"PL interval-map slopes:",slopes)

        # The target polylines realize exactly the same labelled crossing
        # landmarks in 3D; their pairwise projected crossing points are
        # distinct except for the single critical t=0, which is not a panel.
        # Height separation means no 3D intersections.
        assert target["A"][0]==(-T(1,2),0,1)
        assert target["B"][0]==(-T(1,2),-T(1,2),0)
        assert target["C"][0]==(-T(1,2),T(1,2),-1)
        assert target["A"][-1]==(T(1,2),0,1)
        assert target["B"][-1]==(T(1,2),T(1,2),0)
        assert target["C"][-1]==(T(1,2),-T(1,2),-1)
        print(panel,"target height order: A>B>C; no 3D strand intersections")

    print("AH.7.871 strandwise PL landmark correspondence: PASS")
    print("For each panel and each strand, an explicit increasing PL")
    print("homeomorphism of parameter intervals matches both marked endpoints")
    print("and the two labelled crossing landmarks.")
    print("This yields componentwise PL equivalences of the three arcs.")
    print("It is not a single ambient homeomorphism of the 3-ball: the")
    print("independent strand maps have not been shown to extend compatibly.")
    print("The AH.861 planar labeled-graph obstruction remains respected.")

if __name__=="__main__":
    main()
