#!/usr/bin/env python3
"""AH.7.866: exact boundary-motion audit of the Chapter 33 normal-form shear.

The ambient shear sends C_0 to C_t but moves the two endpoints of a
bounded C-arc at z=-1. This verifier records that distinction exactly.
"""
import sympy as sp

t=sp.symbols("t", real=True)
x=sp.symbols("x", real=True)
f=lambda z: sp.Rational(z)*(sp.Rational(z)-1)/2

def F(point):
    xx,yy,zz=point
    return (xx,sp.expand(yy+t*f(zz)),zz)

def main():
    endpoints={
      "A_L":(-sp.Rational(1,2),0,1),
      "A_R":( sp.Rational(1,2),0,1),
      "B_L":(-sp.Rational(1,2),-sp.Rational(1,2),0),
      "B_R":( sp.Rational(1,2), sp.Rational(1,2),0),
      "C_L":(-sp.Rational(1,2), sp.Rational(1,2),-1),
      "C_R":( sp.Rational(1,2),-sp.Rational(1,2),-1),
    }
    expected={
      "A_L":(endpoints["A_L"][0],0,1),
      "A_R":(endpoints["A_R"][0],0,1),
      "B_L":(endpoints["B_L"][0],endpoints["B_L"][1],0),
      "B_R":(endpoints["B_R"][0],endpoints["B_R"][1],0),
      "C_L":(endpoints["C_L"][0],endpoints["C_L"][1]+t,-1),
      "C_R":(endpoints["C_R"][0],endpoints["C_R"][1]+t,-1),
    }
    moving=[]
    for name,p in endpoints.items():
        image=F(p)
        assert image==expected[name],(name,image,expected[name])
        displacement=tuple(sp.simplify(image[i]-p[i]) for i in range(3))
        if any(v!=0 for v in displacement):
            moving.append((name,displacement))
        print(name,"image:",image,"displacement:",displacement)
    assert moving==[("C_L",(0,t,0)),("C_R",(0,t,0))]
    # For any nonzero t, the C endpoints are not fixed.
    assert sp.factor(t)!=0
    # A and B endpoints are fixed, but both C endpoints translate equally.
    assert all(F(endpoints[n])==endpoints[n] for n in ("A_L","A_R","B_L","B_R"))
    assert F(endpoints["C_L"])!=endpoints["C_L"]
    assert F(endpoints["C_R"])!=endpoints["C_R"]
    print("AH.7.866 boundary-motion audit: PASS")
    print("A and B endpoints are fixed.")
    print("Both C endpoints translate by (0,t,0).")
    print("Therefore this shear is an ambient isotopy of the unmarked")
    print("configuration, but is NOT relative to all six marked endpoints.")
    print("No endpoint-fixed isotopy for the finite normal-form tangle is")
    print("claimed by AH.862 without an additional boundary correction.")


if __name__=="__main__":
    main()
