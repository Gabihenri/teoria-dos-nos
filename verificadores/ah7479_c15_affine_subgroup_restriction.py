#!/usr/bin/env python3
"""AH.7.479: restriction of the cup cocycle to the cyclic subgroup <g>."""
DATA={
 "M1":{"x":(2,0,2,0),"y":(0,3,0,1),"a":(0,0,1,0),"expected":(1,0)},
 "M2":{"x":(3,0,2,0),"y":(0,2,0,2),"a":(0,1,0,0),"expected":(0,1)},
 "M3":{"x":(3,0,2,1),"y":(3,-2,2,-1),"a":(0,1,0,0),"expected":(0,-1)},
}
def dot(x,v): return sum(a*b for a,b in zip(x,v))
def main():
    for name,d in DATA.items():
        x,y,a=d["x"],d["y"],d["a"]
        assert dot(x,a)%2==dot(y,a)%2==0
        p,q=dot(x,a)//2,dot(y,a)//2
        assert (p,q)==d["expected"],(name,p,q)
        # g^2=T(a), so <g,T(a)>=<g> is infinite cyclic.
        # H^2(Z;Z)=0, and the inhomogeneous cup cocycle is a coboundary.
        print(name,"(phi(g),psi(g)) =", (p,q),
              "; restricted H^2(Z;Z) class = 0")
    print("PASS: exact restriction to the cyclic affine subgroup.")
if __name__=="__main__": main()
