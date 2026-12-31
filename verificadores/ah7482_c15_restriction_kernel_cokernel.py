#!/usr/bin/env python3
"""AH.7.482: kernel and cokernel of the cup-restriction functional."""
DATA={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
       "a":(0,0,1,0),"x":(2,0,2,0),"y":(0,3,0,1),
       "basis":((0,0,1,0),(0,0,0,1)),"ell":(0,1),"d":1,
       "forced_rows":(0,1),"omitted":(0,1)},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
       "a":(0,1,0,0),"x":(3,0,2,0),"y":(0,2,0,2),
       "basis":((0,1,0,0),(0,0,1,0)),"ell":(0,-2),"d":2,
       "forced_rows":(0,1),"omitted":(0,3)},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
       "a":(0,1,0,0),"x":(3,0,2,1),"y":(3,-2,2,-1),
       "basis":((0,1,0,0),(0,0,1,0)),"ell":(0,2),"d":2,
       "forced_rows":(0,1),"omitted":(0,3)},
}
def mv(H,v):
    return tuple(sum(H[i][j]*v[j] for j in range(4)) for i in range(4))
def dot(x,v): return sum(a*b for a,b in zip(x,v))
def gcd(a,b):
    while b: a,b=b,a%b
    return abs(a)
def main():
    for name,d in DATA.items():
        H,a,x,y,B=d["H"],d["a"],d["x"],d["y"],d["basis"]
        # H-I equations force the two omitted coordinates to vanish:
        # the indicated rows have exactly one nonzero coefficient.
        for row,j in zip(d["forced_rows"],d["omitted"]):
            coeff=tuple(H[row][k]-(1 if row==k else 0) for k in range(4))
            assert coeff[j]!=0 and sum(c!=0 for c in coeff)==1
        assert all(mv(H,b)==b for b in B)
        assert a==B[0]
        p,q=dot(x,a)//2,dot(y,a)//2
        ell=tuple(p*dot(y,b)-q*dot(x,b) for b in B)
        assert ell==d["ell"]
        assert ell[0]==0 and ell[1]!=0
        assert gcd(*ell)==d["d"]
        print(name,"ker(ell) = Z*a; im(ell) =",f"{d['d']}Z",
              "; coker =",f"Z/{d['d']}Z")
    print("PASS: fixed-lattice basis, kernel, image, and cokernel.")
    print("The cokernel is a restriction-map invariant, not automatically H^2 torsion.")
if __name__=="__main__": main()
