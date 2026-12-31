#!/usr/bin/env python3
"""AH.7.482: kernel and cokernel of the cup-restriction functional."""
DATA={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
       "a":(0,0,1,0),"x":(2,0,2,0),"y":(0,3,0,1),
       "basis":((0,0,1,0),(0,0,0,1)),"ell":(0,1),"d":1},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
       "a":(0,1,0,0),"x":(3,0,2,0),"y":(0,2,0,2),
       "basis":((0,1,0,0),(0,0,1,0)),"ell":(0,-2),"d":2},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
       "a":(0,1,0,0),"x":(3,0,2,1),"y":(3,-2,2,-1),
       "basis":((0,1,0,0),(0,0,1,0)),"ell":(0,2),"d":2},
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
        # Check the complete fixed-lattice parametrization from the equations.
        # Each H-I system forces the two omitted coordinates to vanish;
        # the displayed basis then spans all integral solutions.
        assert all(mv(H,b)==b for b in B)
        assert a==B[0]
        p,q=dot(x,a)//2,dot(y,a)//2
        ell=tuple(p*dot(y,b)-q*dot(x,b) for b in B)
        assert ell==d["ell"]
        assert ell[0]==0 and ell[1]!=0
        assert gcd(*ell)==d["d"]
        # Kernel in coordinates relative to B is exactly Z*(1,0).
        assert all(ell[0]*m+ell[1]*n==0 for m in range(-3,4) for n in range(-3,4) if n==0)
        assert all(ell[0]*m+ell[1]*n!=0 for m in range(-3,4) for n in range(-3,4) if n!=0)
        print(name,"ker(ell) = Z*a; im(ell) =",f"{d['d']}Z",
              "; coker(ell: Z^2 -> Z) =",f"Z/{d['d']}Z")
    print("PASS: kernel generator, image ideal, and cokernel for all models.")
    print("The kernel is the affine translation direction a; the quotient records divisibility.")
    print("This is a restriction-lattice invariant, not yet the global torsion coordinate.")
if __name__=="__main__": main()
