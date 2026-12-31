#!/usr/bin/env python3
"""AH.7.480: cup restriction to a rank-two subgroup <g,T(b)>."""
DATA={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
       "a":(0,0,1,0),"b":(0,0,0,1),"x":(2,0,2,0),"y":(0,3,0,1)},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
       "a":(0,1,0,0),"b":(0,0,1,0),"x":(3,0,2,0),"y":(0,2,0,2)},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
       "a":(0,1,0,0),"b":(0,0,1,0),"x":(3,0,2,1),"y":(3,-2,2,-1)},
}
def mv(H,v):
    return tuple(sum(H[i][j]*v[j] for j in range(4)) for i in range(4))
def dot(x,v): return sum(i*j for i,j in zip(x,v))
def main():
    expected={"M1":1,"M2":-2,"M3":2}
    for name,d in DATA.items():
        H,a,b,x,y=d["H"],d["a"],d["b"],d["x"],d["y"]
        assert mv(H,a)==a and mv(H,b)==b
        assert a!=b and a!=tuple(-z for z in b)
        assert dot(x,a)%2==dot(y,a)%2==0
        p,q=dot(x,a)//2,dot(y,a)//2
        xb,yb=dot(x,b),dot(y,b)
        # g and T(b) commute; g^2=T(a), with a,b independent.
        # Thus <g,T(b)> is free abelian of rank two.
        determinant=p*yb-q*xb
        assert determinant==expected[name],(name,determinant)
        # Restriction of phi wedge psi to the ordered basis (g,T(b)).
        print(name,"(p,q) =", (p,q),"; (x(b),y(b)) =", (xb,yb),
              "; cup evaluation =",determinant)
    print("PASS: exact rank-two subgroup cup restrictions.")
    print("M1 restriction is primitive; M2/M3 restrictions are twice a generator.")
    print("These restrictions constrain the global class but do not alone identify its torsion coordinate.")
if __name__=="__main__": main()
