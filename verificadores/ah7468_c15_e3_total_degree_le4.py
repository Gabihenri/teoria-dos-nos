#!/usr/bin/env python3
"""AH.7.468: exact E3 terms in total degrees 0 through 4."""
from itertools import combinations
from sympy import Matrix, eye
from sympy.matrices.normalforms import smith_normal_decomp
from sympy.polys.domains import ZZ

DATA = {
 "M1": (Matrix([[-1,0,0,0],[0,-1,0,0],[2,0,1,0],[0,6,0,1]]), Matrix([0,0,1,0])),
 "M2": (Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,0],[0,0,0,-1]]), Matrix([0,1,0,0])),
 "M3": (Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,1],[0,0,0,-1]]), Matrix([0,1,0,0])),
}

def exterior(H,k):
    ix=list(combinations(range(4),k))
    return Matrix([[H.extract(I,J).det() for J in ix] for I in ix]),ix

def kernel(A):
    D,U,V=smith_normal_decomp(A,domain=ZZ)
    r=sum(D[i,i]!=0 for i in range(min(D.rows,D.cols)))
    return V[:,r:]

def coordinates(K,B):
    piv=next(rows for rows in combinations(range(K.rows),K.cols)
             if K[list(rows),:].det()!=0)
    X=K[list(piv),:].inv()*B[list(piv),:]
    assert K*X==B and all(x.q==1 for x in X)
    return X

def quotient(K,action):
    X=coordinates(K,action)
    D,U,V=smith_normal_decomp(X,domain=ZZ)
    r=sum(D[i,i]!=0 for i in range(min(D.rows,D.cols)))
    return X,D,U,V,[abs(int(D[i,i])) for i in range(r)]

def contraction(a,c,ix,k):
    if k==2:
        out=Matrix.zeros(4,1)
        for z,(i,j) in zip(c,ix):
            out[i,0]-=z*a[j]; out[j,0]+=z*a[i]
        return out
    if k==3:
        pairs=list(combinations(range(4),2)); pos={p:i for i,p in enumerate(pairs)}
        out=Matrix.zeros(6,1)
        for z,(i,j,l) in zip(c,ix):
            out[pos[(j,l)],0]+=z*a[i]
            out[pos[(i,l)],0]-=z*a[j]
            out[pos[(i,j)],0]+=z*a[l]
        return out
    raise ValueError(k)

def subgroup_order(D,U,gens):
    mods=[abs(int(D[i,i])) for i in range(min(D.rows,D.cols))]
    residues=[]
    for g in gens:
        ug=U*g
        residues.append(tuple(int(ug[i])%mods[i] for i in range(len(mods))))
    S={(0,)*len(mods)}
    for g in residues:
        old=list(S)
        S.update(tuple((x[i]+g[i])%mods[i] for i in range(len(mods))) for x in old)
    return len(S),residues

def in_column_lattice(A,b):
    D0,_,_=smith_normal_decomp(A,domain=ZZ)
    D1,_,_=smith_normal_decomp(A.row_join(b),domain=ZZ)
    r0=sum(D0[i,i]!=0 for i in range(min(D0.rows,D0.cols)))
    r1=sum(D1[i,i]!=0 for i in range(min(D1.rows,D1.cols)))
    if r0!=r1: return False
    p0=1; p1=1
    for i in range(r0):
        p0*=abs(int(D0[i,i])); p1*=abs(int(D1[i,i]))
    return p0==p1

def induced_even(H,a,k):
    W,ix=exterior(H.T,k); Wt,ixt=exterior(H.T,k-1)
    Ks=kernel(W-eye(W.rows)); Kt=kernel(Wt-eye(Wt.rows))
    Xs,Ds,Us,Vs,ds=quotient(Ks,eye(W.rows)+W)
    Xt,Dt,Ut,Vt,dt=quotient(Kt,eye(Wt.rows)+Wt)
    # Verify that every source coboundary relation maps to a target coboundary.
    for j in range(Xs.cols):
        rel=Ks*Xs[:,j]
        c=contraction(a,rel,ix,k)
        z=coordinates(Kt,c)
        assert in_column_lattice(Xt,z), ("map not well-defined",k,j)
    Sinv=Us.inv(); gens=[]
    for j,d in enumerate(ds):
        if d>1:
            raw=Ks*Sinv[:,j]
            c=contraction(a,raw,ix,k)
            assert (Wt-eye(Wt.rows))*c==Matrix.zeros(Wt.rows,1)
            gens.append(coordinates(Kt,c))
    image_order,residues=subgroup_order(Dt,Ut,gens)
    return ds,dt,image_order

def main():
    expected={"M1":{"d02":2,"d22":2,"d23":2},
              "M2":{"d02":1,"d22":1,"d23":1},
              "M3":{"d02":1,"d22":1,"d23":1}}
    for name,(H,a) in DATA.items():
        assert H*H==eye(4) and H*a==a
        W2,pairs=exterior(H.T,2)
        K0=kernel(W2-eye(6)); Kt=kernel(H.T-eye(4))
        Xt,Dt,Ut,Vt,dt=quotient(Kt,eye(4)+H.T)
        ims=[]
        for j in range(K0.cols):
            c=contraction(a,K0[:,j],pairs,2)
            assert (H.T-eye(4))*c==Matrix.zeros(4,1)
            ims.append(coordinates(Kt,c))
        d02,_=subgroup_order(Dt,Ut,ims)
        d22s,d22t,d22=induced_even(H,a,2)
        d23s,d23t,d23=induced_even(H,a,3)
        assert d02==expected[name]["d02"],(name,"d02",d02)
        assert d22==expected[name]["d22"],(name,"d22",d22)
        assert d23==expected[name]["d23"],(name,"d23",d23)
        print(name,"d2(0,2) image order",d02,
              "; d2(2,2) source/target/image",d22s,d22t,d22,
              "; d2(2,3) source/target/image",d23s,d23t,d23)
    print("PASS: exact Smith calculations for d2^(0,2), d2^(2,2), d2^(2,3).")
    print("Together with AH.7.458-467, these determine E3 in total degrees <=4.")

if __name__=="__main__":
    main()
