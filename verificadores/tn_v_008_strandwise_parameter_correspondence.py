#!/usr/bin/env python3
"""AH.7.863: exact strandwise PL reparameterization to Chapter 33 normal form.

This compares marked endpoint and crossing parameters along each individual
strand. It does not claim a planar homeomorphism of the diagrams.
"""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_ch33_combinatorial_correspondence.py"
spec=importlib.util.spec_from_file_location("ah859",SOURCE)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
inv=m.inv
PAIRS=m.PAIRS
LABELS=("A","B","C")


def strand_events(paths):
    out={n:[] for n in LABELS}
    for a,b in PAIRS:
        hits=[]
        for i,(p,q) in enumerate(zip(paths[a],paths[a][1:])):
            for j,(r,s) in enumerate(zip(paths[b],paths[b][1:])):
                h=m.cross(p,q,r,s)
                if h is not None:
                    point,u,v=h
                    hits.append((point,sp.Rational(i)+u,sp.Rational(j)+v))
        unique={}
        for point,ta,tb in hits:
            unique[point]=(ta,tb)
        assert len(unique)==1,(a+b,unique)
        _,(ta,tb)=next(iter(unique.items()))
        out[a].append((ta,a+b))
        out[b].append((tb,a+b))
    return {n:tuple(sorted(rows)) for n,rows in out.items()}


def normal_x(panel):
    t=sp.Rational(1,4) if panel=="before" else sp.Rational(-1,4)
    return {"AB":sp.Integer(0),"AC":t,"BC":t/2}


def main():
    states=inv.states_on_common_disk()
    for panel in ("before","after"):
        events=strand_events(states[panel])
        xs=normal_x(panel)
        print(panel,"normal-form parameter",sp.Rational(1,4) if panel=="before" else sp.Rational(-1,4))
        for strand in LABELS:
            # Common-disk path parameter is segment index plus local fraction.
            source=[sp.Integer(0)]
            source.extend(param for param,_ in events[strand])
            source.append(sp.Integer(len(states[panel][strand])-1))
            # The target x-coordinates are endpoints +/-1/2 and crossing x's.
            target=[sp.Rational(-1,2)]
            target.extend(xs[pair] for _,pair in events[strand])
            target.append(sp.Rational(1,2))
            assert len(source)==len(target),(strand,source,target)
            assert all(source[i]<source[i+1] for i in range(len(source)-1)),(strand,source)
            assert all(target[i]<target[i+1] for i in range(len(target)-1)),(strand,target)
            # Explicit increasing PL map between each source parameter and x.
            slopes=[sp.factor((target[i+1]-target[i])/(source[i+1]-source[i]))
                    for i in range(len(source)-1)]
            assert all(s>0 for s in slopes),(strand,slopes)
            print("strand",strand,"source knots:",source)
            print("strand",strand,"normal-form x knots:",target)
            print("strand",strand,"positive PL slopes:",slopes)
    print("AH.7.863 strandwise PL parameter correspondence: PASS")
    print("Each labeled strand has an explicit increasing PL reparameterization")
    print("matching both marked endpoints and its two labeled crossing events.")
    print("This establishes parameter-level correspondence of individual arcs.")
    print("It does not construct a common planar homeomorphism or a global")
    print("pointwise ambient conjugacy between the two diagrams.")


if __name__=="__main__":
    main()
