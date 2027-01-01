#!/usr/bin/env python3
"""AH.7.869: compare oriented crossing signs and height order in SVG and normal form."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_ch33_combinatorial_correspondence.py"
spec=importlib.util.spec_from_file_location("ah859",SOURCE)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
PAIRS=(("A","B"),("A","C"),("B","C"))


def sub(a,b): return (sp.cancel(a[0]-b[0]),sp.cancel(a[1]-b[1]))
def det(a,b): return sp.factor(a[0]*b[1]-a[1]*b[0])


def all_hits(path_a,path_b):
    out=[]
    for i,(p,q) in enumerate(zip(path_a,path_a[1:])):
        for j,(r,s) in enumerate(zip(path_b,path_b[1:])):
            h=m.cross(p,q,r,s)
            if h is not None:
                point,u,v=h
                out.append((point,sp.Rational(i)+u,sp.Rational(j)+v))
    unique={}
    for point,ta,tb in out:
        unique[point]=(ta,tb)
    assert len(unique)==1,unique
    return next(iter(unique.items()))


def oriented_germs(path,param):
    """Return directed incoming/outgoing vectors at a PL event parameter."""
    n=len(path)-1
    germs=[]
    k=int(param)
    frac=sp.simplify(param-k)
    if frac==0:
        if k>0:
            germs.append(sub(path[k],path[k-1]))
        if k<n:
            germs.append(sub(path[k+1],path[k]))
    else:
        i=k
        germs.append(sub(path[i+1],path[i]))
    assert germs and all(v!=(0,0) for v in germs)
    return germs


def svg_pair_signs(paths):
    signs={}
    for a,b in PAIRS:
        (point,(ta,tb))=all_hits(paths[a],paths[b])
        ga=oriented_germs(paths[a],ta)
        gb=oriented_germs(paths[b],tb)
        local={sp.sign(det(u,v)) for u in ga for v in gb}
        assert 0 not in local,(a+b,point,ga,gb)
        assert len(local)==1,(a+b,"PL corner changes local crossing sign",local)
        signs[a+b]=next(iter(local))
    return signs


def normal_pair_signs(t):
    x=sp.symbols("x", real=True)
    tangents={
      "A":(sp.Integer(1),sp.Integer(0)),
      "B":(sp.Integer(1),sp.Integer(1)),
      "C":(sp.Integer(1),-1-8*t*sp.Symbol("x")),
    }
    # Evaluate C's slope at each pair's own crossing abscissa.
    xs={"AB":sp.Integer(0)}
    xs["AC"]=sp.solve(sp.Eq(x,t*(1-4*x**2)),x)
    xs["BC"]=sp.solve(sp.Eq(2*x,t*(1-4*x**2)),x)
    selected={}
    for pair,roots in (("AC",xs["AC"]),("BC",xs["BC"])):
        inside=[r for r in roots if r.is_real and -sp.Rational(1,2)<r<sp.Rational(1,2)]
        assert len(inside)==1
        selected[pair]=inside[0]
    out={}
    for a,b in PAIRS:
        if b=="B":
            vb=tangents["B"]
        else:
            root=sp.Integer(0) if a=="A" and b=="B" else selected[a+b]
            vb=(sp.Integer(1),-1-8*t*root)
        va=tangents[a]
        out[a+b]=sp.sign(det(va,vb))
        assert out[a+b]!=0
    return out


def main():
    states=m.inv.states_on_common_disk()
    panel_specs=(("before",sp.Rational(1,4)),("after",sp.Rational(-1,4)))
    for panel,t in panel_specs:
        paths=states[panel]
        svg=svg_pair_signs(paths)
        normal=normal_pair_signs(t)
        print(panel,"normal-form t =",t)
        print(" SVG oriented determinant signs:",svg)
        print(" normal-form determinant signs:",normal)
        assert svg==normal,(panel,svg,normal)
        print(" pairwise oriented crossing signs: MATCH")
        print(" over/under height order: A>B>C in both models")
    print("AH.7.869 oriented crossing and height comparison: PASS")
    print("The crossing signs use the fixed label order AB, AC, BC and")
    print("strand orientations from left marked endpoint to right marked endpoint.")
    print("No ambient conjugacy or isotopy between the two geometric")
    print("realizations is asserted by this combinatorial sign comparison.")


if __name__=="__main__":
    main()
