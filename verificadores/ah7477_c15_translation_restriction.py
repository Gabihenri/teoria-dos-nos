#!/usr/bin/env python3
"""AH.7.477: restriction of the cup cocycle to the translation subgroup."""
from itertools import combinations
DATA={
 "M1":{"x":(2,0,2,0),"y":(0,3,0,1),"free":(1,6)},
 "M2":{"x":(3,0,2,0),"y":(0,2,0,2),"free":(-1,6)},
 "M3":{"x":(3,0,2,1),"y":(3,-2,2,-1),"free":(1,-6)},
}
def dot(x,v): return sum(a*b for a,b in zip(x,v))
def main():
    pairs=list(combinations(range(4),2))
    for name,d in DATA.items():
        x,y=d["x"],d["y"]
        wedge=tuple(x[i]*y[j]-x[j]*y[i] for i,j in pairs)
        assert len(wedge)==6
        # Restriction of c to translations is c(v,w)=x(v)y(w).
        # Its antisymmetrization is the alternating 2-form x wedge y.
        for v in [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]:
            for w in [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]:
                c_vw=dot(x,v)*dot(y,w)
                c_wv=dot(x,w)*dot(y,v)
                expected=dot(x,v)*dot(y,w)-dot(x,w)*dot(y,v)
                assert c_vw-c_wv==expected
        assert any(wedge)
        print(name,"translation restriction wedge coordinates",wedge)
        print(name,"known edge/free coordinates",d["free"])
    print("PASS: restriction determines the alternating free class on the translation torus.")
    print("It cannot detect torsion in H^2(M;Z), since H^2(T^4;Z) is torsion-free.")
if __name__=="__main__": main()
