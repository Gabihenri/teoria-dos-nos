#!/usr/bin/env python3
"""AH.7.531-C15: exact relation audit for the class-two central-lift ansatz."""
# Reproducible exhaustive enumeration over all 2^11 binary parameter tuples.
import importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location("ah7529",Path("verificadores/ah7529_c15_class2_central_lift_constraints.py"))
base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)
ZERO=(0,0,0,0)
ID=(ZERO,0)

def addv(v,w): return tuple(x+y for x,y in zip(v,w))
def negv(v): return tuple(-x for x in v)
def scale(v,n): return tuple(n*x for x in v)

def f(v,w,c):
    # Canonical normal form t_0^v0 ... t_3^v3 and [t_i,t_j]=z^cij.
    return sum(v[i]*w[j]*c[k] for k,(i,j) in enumerate(base.PAIRS) if i>j)%2

def mul(x,y,c):
    v,k=x;w,l=y
    return (addv(v,w),(k+l+f(v,w,c))%2)

def power(x,n,c):
    out=ID
    if n<0: x=inv(x,c);n=-n
    while n:
        if n&1: out=mul(out,x,c)
        x=mul(x,x,c);n//=2
    return out

def inv(x,c):
    v,k=x
    return (negv(v),(k+f(v,negv(v),c))%2)

def comm(x,y,c):
    return mul(mul(mul(x,y,c),inv(x,c),c),inv(y,c),c)

def phi(x,H,b,c):
    v,k=x;out=(ZERO,k)
    for i,n in enumerate(v):
        col=tuple(H[j][i] for j in range(4))
        out=mul(out,power((col,b[i]),n,c),c)
    return out

def valid(H,a,params):
    c=params[:6];b=params[6:10];q=params[10]
    # All six defining commutator relations are preserved by phi.
    for idx,(i,j) in enumerate(base.PAIRS):
        ti=tuple(1 if k==i else 0 for k in range(4))
        tj=tuple(1 if k==j else 0 for k in range(4))
        if comm(phi((ti,0),H,b,c),phi((tj,0),H,b,c),c)!=(ZERO,c[idx]):
            return False
    # phi^2(t_j) = conjugation by s^2 = z^q t^a; q is central.
    ta=(a,0); tai=inv(ta,c)
    for j in range(4):
        ej=tuple(1 if k==j else 0 for k in range(4))
        lhs=phi(phi((ej,0),H,b,c),H,b,c)
        rhs=mul(mul(ta,(ej,0),c),tai,c)
        if lhs!=rhs:return False
    # Since s commutes with s^2, phi(t^a)=t^a.
    if phi((a,0),H,b,c)!=(a,0):return False
    return True

def main():
    from itertools import product
    for name,d in base.MODELS.items():
        H,a=d["H"],d["a"]
        valid_params=[p for p in product((0,1),repeat=11) if valid(H,a,p)]
        print(name,"all 2^11 parameter tuples tested =",2**11)
        print(name,"tuples satisfying full implemented relation audit =",len(valid_params))
        # Verify the earlier linear necessary conditions contain every valid tuple.
        for p in valid_params:
            c=p[:6];b=p[6:10]
            for j in range(4):
                lhs=b[j]+sum(b[k]*H[k][j] for k in range(4))
                for idx,(u,v) in enumerate(base.PAIRS):
                    if u==j: lhs+=c[idx]*a[v]
                    if v==j: lhs+=c[idx]*a[u]
                assert lhs%2==0
        print(name,"all survivors satisfy AH.529 necessary equations.")
    print("PASS: exact class-two group-law audit of commutators, conjugation-square, and phi(t^a)=t^a.")
    print("This remains a presentation-ansatz audit, not a proof that all central extensions are covered.")

if __name__=="__main__":main()
