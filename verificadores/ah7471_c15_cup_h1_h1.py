#!/usr/bin/env python3
"""AH.7.471: exact cup product of the two free H1 generators in gr^0 H2."""
from itertools import combinations, product
from sympy import Matrix, eye, ilcm
from sympy.matrices.normalforms import smith_normal_decomp, hermite_normal_form
from sympy.polys.domains import ZZ

DATA = {
 "M1": (Matrix([[-1,0,0,0],[0,-1,0,0],[2,0,1,0],[0,6,0,1]]),
        Matrix([0,0,1,0]),
        [Matrix([2,0,2,0]),Matrix([0,3,0,1])]),
 "M2": (Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,0],[0,0,0,-1]]),
        Matrix([0,1,0,0]),
        [Matrix([3,0,2,0]),Matrix([0,2,0,2])]),
 "M3": (Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,1],[0,0,0,-1]]),
        Matrix([0,1,0,0]),
        [Matrix([3,0,2,1]),Matrix([3,-2,2,-1])]),
}

def smith(A):
    return smith_normal_decomp(A,domain=ZZ)

def kernel(A):
    D,U,V=smith(A)
    r=sum(D[i,i]!=0 for i in range(min(D.rows,D.cols)))
    return V[:,r:]

def coordinates(K,B):
    piv=next(rows for rows in combinations(range(K.rows),K.cols)
             if K[list(rows),:].det()!=0)
    X=K[list(piv),:].inv()*B[list(piv),:]
    assert K*X==B and all(x.q==1 for x in X)
    return X

def wedge(u,v):
    return Matrix([u[i]*v[j]-u[j]*v[i]
                   for i,j in combinations(range(4),2)])

def congruence_kernel(D,relations):
    # Kernel of Z^2 --D--> Z^2 / relations*Z^2.
    S,U,V=smith(relations)
    ds=[abs(int(S[i,i])) for i in range(2)]
    assert all(d>0 for d in ds)
    modulus=ilcm(*ds)
    good=[]
    for z in product(range(modulus),repeat=2):
        y=U*D*Matrix(z)
        if all(int(y[i])%ds[i]==0 for i in range(2)):
            good.append(Matrix(z))
    generators=Matrix.hstack(modulus*eye(2),*good)
    return hermite_normal_form(generators),ds

def main():
    expected={"M1":(1,6),"M2":(-2,6),"M3":(2,-6)}
    for name,(H,a,h1) in DATA.items():
        assert H*H==eye(4) and H*a==a
        K1=kernel(H.T-eye(4))
        for x in h1:
            assert (H.T-eye(4))*x==Matrix.zeros(4,1)
            assert int((x.dot(a))%2)==0
        B1=Matrix.hstack(*h1)
        C1=coordinates(K1,B1)
        # The two H1 generators form exactly the transgression kernel.
        assert abs(int(C1.det()))==2

        W2,ix=exterior_matrix(H.T,2)
        K2=kernel(W2-eye(6))
        C=Matrix.zeros(4,6)
        for j,(i,k) in enumerate(ix):
            C[i,j]=-a[k]; C[k,j]=a[i]
        D=coordinates(K1,C*K2)
        relations=coordinates(K1,(eye(4)+H.T)*eye(4))  # norm image N(M), not N(M^C2)
        L,mods=congruence_kernel(D,relations)
        K20=K2*L
        assert K20.cols==2
        w=wedge(h1[0],h1[1])
        cup=coordinates(K20,w)
        result=tuple(int(cup[i]) for i in range(2))
        assert result==expected[name],(name,result)
        assert (K20*cup)==w
        print(name,"target quotient invariant factors",mods,
              "; E_inf^(0,2) kernel basis coordinates",L.tolist(),
              "; [x1 cup x2] coordinates",result)
    print("PASS: exact integral lattice computation using the full norm image (I+H^T)Z^4 in the d2 target.")
    print("The projection is primitive only for M1; for M2/M3 it is twice a primitive class. The torsion component is audited separately.")

def exterior_matrix(H,k):
    ix=list(combinations(range(4),k))
    return Matrix([[H.extract(I,J).det() for J in ix] for I in ix]),ix

if __name__=="__main__":
    main()
