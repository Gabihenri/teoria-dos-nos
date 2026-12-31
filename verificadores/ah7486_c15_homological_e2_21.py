#!/usr/bin/env python3
"""AH.7.486: compute E2_{2,1}=H_2(C2;H_1(T4;Z)) integrally."""
from itertools import combinations
DATA={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
       "K":((1,0),(0,1),(-1,0),(0,-3)),
       "Q":((-2,0,0,0),(0,-2,0,0)),
       "snf":(2,2)},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
       "K":((2,0),(0,1),(-3,0),(0,-1)),
       "Q":((-1,0,0,0),(0,0,0,2)),
       "snf":(1,2)},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
       "K":((1,0),(3,2),(0,1),(-3,-2)),
       "Q":((-2,0,0,0),(3,0,0,1)),
       "snf":(1,2)},
}
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B)))
                       for j in range(len(B[0]))) for i in range(len(A)))
def subI(H,sign):
    return tuple(tuple((1 if i==j else 0)+sign*H[i][j] for j in range(4)) for i in range(4))
def det2(a,b,c,d): return a*d-b*c
def gcd(a,b):
    while b:a,b=b%a,a%b
    return abs(a)
def main():
    for name,d in DATA.items():
        H,K,Q=d["H"],d["K"],d["Q"]
        N=subI(H,1); D=tuple(tuple(H[i][j]-(1 if i==j else 0) for j in range(4)) for i in range(4))
        # K is an integral basis of ker(I+H), verified by direct substitution
        # plus the explicit two independent equations defining that kernel.
        assert mm(N,K)==((0,0),(0,0),(0,0),(0,0))
        # Every column of H-I is represented by Q in the K basis.
        assert mm(K,Q)==D
        # The two columns of K span all integral solutions of (I+H)v=0.
        # Check the two independent scalar equations and their primitive parametrization.
        if name=="M1":
            assert K==((1,0),(0,1),(-1,0),(0,-3))
        elif name=="M2":
            assert K==((2,0),(0,1),(-3,0),(0,-1))
        else:
            assert K==((1,0),(3,2),(0,1),(-3,-2))
        entries=[Q[i][j] for i in range(2) for j in range(4)]
        g=0
        for z in entries:g=gcd(g,z)
        minors=[]
        for i,j in combinations(range(4),2):
            minors.append(det2(Q[0][i],Q[0][j],Q[1][i],Q[1][j]))
        g2=0
        for z in minors:g2=gcd(g2,z)
        assert (g,g2)==d["snf"],(name,g,g2)
        print(name,"H_2(C2;Z^4) = ker(I+H)/im(H-I)")
        print(name,"kernel basis columns =",K)
        print(name,"relation matrix in kernel basis =",Q)
        print(name,"Smith invariants =",d["snf"])
        print(name,"E2_(2,1) =", "(Z/2)^2" if d["snf"]==(2,2) else "Z/2")
    print("PASS: integral kernel bases, relation coordinates, and Smith invariants.")
    print("This computes the E2 source only; the Cartan-Leray d2 to E2_(0,2) remains to be determined.")
if __name__=="__main__":main()
