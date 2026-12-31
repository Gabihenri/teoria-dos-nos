#!/usr/bin/env python3
"""AH.7.481: cup restriction functional on the full fixed translation lattice."""
DATA={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
       "a":(0,0,1,0),"x":(2,0,2,0),"y":(0,3,0,1),
       "fixed":((0,0,1,0),(0,0,0,1)),"expected":(0,1),"image_gcd":1},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
       "a":(0,1,0,0),"x":(3,0,2,0),"y":(0,2,0,2),
       "fixed":((0,1,0,0),(0,0,1,0)),"expected":(0,-2),"image_gcd":2},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
       "a":(0,1,0,0),"x":(3,0,2,1),"y":(3,-2,2,-1),
       "fixed":((0,1,0,0),(0,0,1,0)),"expected":(0,2),"image_gcd":2},
}
def mv(H,v):
    return tuple(sum(H[i][j]*v[j] for j in range(4)) for i in range(4))
def dot(x,v): return sum(a*b for a,b in zip(x,v))
def gcd(a,b):
    while b: a,b=b,a%b
    return abs(a)
def main():
    for name,d in DATA.items():
        H,a,x,y,F=d["H"],d["a"],d["x"],d["y"],d["fixed"]
        assert mv(H,a)==a
        assert all(mv(H,b)==b for b in F)
        assert dot(x,a)%2==dot(y,a)%2==0
        p,q=dot(x,a)//2,dot(y,a)//2
        vals=tuple(p*dot(y,b)-q*dot(x,b) for b in F)
        assert vals==d["expected"],(name,vals)
        image=gcd(*vals)
        assert image==d["image_gcd"]
        # a is the first fixed basis vector in each model and has zero determinant.
        assert vals[0]==0
        print(name,"fixed-lattice basis",F)
        print(name,"restriction functional coordinates",vals,
              "; image ideal =",f"{image}Z")
    print("PASS: exact restriction functional on the full rank-two fixed lattice.")
    print("M1 is primitive; M2 and M3 have image 2Z.")
    print("This does not by itself identify the torsion coordinate in global H^2.")
if __name__=="__main__": main()
