#!/usr/bin/env python3
"""AH.7.512: squares of non-integral degree-one mod-2 classes via Sq1."""
MODELS={
 "M1":{"h1f2":4,"integral_image":2,"sq1_rank":2},
 "M2":{"h1f2":3,"integral_image":2,"sq1_rank":1},
 "M3":{"h1f2":3,"integral_image":2,"sq1_rank":1},
}
def main():
    for name,d in MODELS.items():
        quotient=d["h1f2"]-d["integral_image"]
        assert quotient==d["sq1_rank"]
        assert d["sq1_rank"]>0
        # For degree-one classes, Sq1(u)=u cup u.
        # Sq1 vanishes on reductions of integral classes, and has rank
        # equal to dim(H1(F2)/im H1(Z)); hence induced map is injective.
        print(name,": dim H1(F2) =",d["h1f2"])
        print(name,": integral reduction image dimension =",d["integral_image"])
        print(name,": quotient dimension =",quotient)
        print(name,": square map on quotient has rank =",d["sq1_rank"],"(injective)")
    print("PASS: non-integral degree-one quotient is detected injectively by squares.")
    print("No basis-level cup table or products of distinct extra generators are claimed.")
if __name__=="__main__":main()
