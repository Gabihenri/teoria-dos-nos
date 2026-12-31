#!/usr/bin/env python3
"""AH.7.487: integral affine extension class in H^2(C2; Z^4)."""
from itertools import combinations
DATA={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
       "F":((0,0),(0,0),(1,0),(0,1)),
       "Q":((2,0,2,0),(0,6,0,2)),"a":(1,0),
       "twice_column":0,"snf":(2,2)},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
       "F":((0,0),(1,0),(0,1),(0,0)),
       "Q":((0,2,0,2),(3,0,2,0)),"a":(1,0),
       "twice_column":1,"snf":(1,2)},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
       "F":((0,0),(1,0),(0,1),(0,0)),
       "Q":((0,2,0,2),(3,0,2,1)),"a":(1,0),
       "twice_column":1,"snf":(1,2)},
}
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B)))
                       for j in range(len(B[0]))) for i in range(len(A)))
def gcd(a,b):
    while b:a,b=b,a%b
    return abs(a)
def main():
    for name,d in DATA.items():
        H,F,Q=d["H"],d["F"],d["Q"]
        Iplus=tuple(tuple((1 if i==j else 0)+H[i][j] for j in range(4)) for i in range(4))
        assert mm(H,F)==F
        assert mm(F,Q)==Iplus
        # H-I equations force exactly the two omitted coordinates to vanish.
        if name=="M1":
            assert H[0][0]-1==-2 and H[1][1]-1==-2
            assert all(H[0][j]==0 for j in range(1,4))
            assert all(H[1][j]==0 for j in (0,2,3))
        else:
            assert H[0][0]-1==-2 and H[3][3]-1==-2
            assert all(H[0][j]==0 for j in range(1,4))
            assert all(H[3][j]==0 for j in range(3))
        entries=[z for row in Q for z in row]
        g=0
        for z in entries:g=gcd(g,z)
        minors=[]
        for i,j in combinations(range(4),2):
            minors.append(Q[0][i]*Q[1][j]-Q[0][j]*Q[1][i])
        g2=0
        for z in minors:g2=gcd(g2,z)
        snf=(g,g2//g)
        assert snf==d["snf"],(name,snf)
        a=d["a"]
        assert a==(1,0)
        # Every first coordinate of Qz is even, so a is not in im(Q).
        assert all(Q[0][j]%2==0 for j in range(4))
        # Twice a is exactly the designated column of Q.
        col=d["twice_column"]
        assert (Q[0][col],Q[1][col])==(2,0)
        print(name,"H^2(C2;L) =",snf,
              "; affine class [a] has exact order 2")
    print("PASS: invariant lattice, quotient SNF, and nonzero order-two affine class.")
    print("This identifies the extension class; it does not yet compute homological d2.")
if __name__=="__main__":main()
