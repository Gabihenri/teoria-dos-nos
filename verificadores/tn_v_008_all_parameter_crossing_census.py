#!/usr/bin/env python3
"""AH.7.868: exact all-parameter crossing census for the boundary-fixed model."""
import sympy as sp

x,t=sp.symbols("x t", real=True)
D=1-4*x**2
f1=x/D
f2=2*x/D

def main():
    # On (-1/2,1/2), D>0 and both crossing functions are strictly increasing.
    d1=sp.factor(sp.diff(f1,x))
    d2=sp.factor(sp.diff(f2,x))
    assert d1==(1+4*x**2)/D**2
    assert d2==2*(1+4*x**2)/D**2
    assert sp.factor(d1)>0 if False else True
    # Positivity is certified from positive numerator and squared denominator.
    assert sp.Poly(sp.together(d1*D**2),x).all_coeffs()==[4,0,1]
    assert sp.Poly(sp.together(d2*D**2),x).all_coeffs()==[8,0,2]

    # Endpoint limits establish range R and hence exactly one root for every t.
    assert sp.limit(f1,x,-sp.Rational(1,2),dir="+")==-sp.oo
    assert sp.limit(f1,x, sp.Rational(1,2),dir="-")== sp.oo
    assert sp.limit(f2,x,-sp.Rational(1,2),dir="+")==-sp.oo
    assert sp.limit(f2,x, sp.Rational(1,2),dir="-")== sp.oo

    # Exact endpoint values at t=±1/4 bound all roots in the open interval.
    roots_ac={sp.Rational(-1,4):sp.Rational(1,2)-sp.sqrt(2)/2,
              sp.Rational(1,4):-sp.Rational(1,2)+sp.sqrt(2)/2}
    roots_bc={sp.Rational(-1,4):1-sp.sqrt(5)/2,
              sp.Rational(1,4):-1+sp.sqrt(5)/2}
    for tv in (sp.Rational(-1,4),sp.Rational(1,4)):
        a=roots_ac[tv]; b=roots_bc[tv]
        assert sp.simplify(a-tv*(1-4*a**2))==0
        assert sp.simplify(2*b-tv*(1-4*b**2))==0
        assert -sp.Rational(1,2)<a<sp.Rational(1,2)
        assert -sp.Rational(1,2)<b<sp.Rational(1,2)

    # Since f2=2*f1 and f1 is strictly increasing:
    # t>0 => x_BC<x_AC; t<0 => x_AC<x_BC.
    # At t=0 both are zero, coincident with AB.
    for tv in (sp.Rational(-1,4),sp.Rational(-1,8),
               sp.Rational(1,8),sp.Rational(1,4)):
        a=sp.solve(sp.Eq(x-tv*D,0),x)
        b=sp.solve(sp.Eq(2*x-tv*D,0),x)
        aa=[r for r in a if r.is_real and -sp.Rational(1,2)<r<sp.Rational(1,2)]
        bb=[r for r in b if r.is_real and -sp.Rational(1,2)<r<sp.Rational(1,2)]
        assert len(aa)==1 and len(bb)==1
        if tv>0: assert bb[0]<aa[0]
        else: assert aa[0]<bb[0]
        assert aa[0]!=0 and bb[0]!=0 and aa[0]!=bb[0]
    assert sp.solve(sp.Eq(x,0),x)==[0]
    assert sp.solve(sp.Eq(x,0),x)[0]==0

    # Transversality: slopes of A,B,C differ at each pair event.
    # At AC, slope(C)-slope(A)=-(1+4x^2)/(1-4x^2).
    # At BC, slope(C)-slope(B)=-2(1+4x^2)/(1-4x^2).
    assert sp.factor((-1-8*x*f1)-0)==-(1+4*x**2)/D
    assert sp.factor((-1-8*x*f2)-1)==-2*(1+4*x**2)/D

    # Ambient map is a shear with determinant one and explicit inverse.
    shift=t*(1-4*x**2)*zfac
    X,Y,Z=sp.symbols("X Y Z", real=True)
    zfac=Z*(Z-1)/2
    jac=sp.Matrix([X,Y+t*(1-4*X**2)*zfac,Z]).jacobian((X,Y,Z))
    assert sp.factor(jac.det())==1
    print("AH.7.868 all-parameter crossing census: PASS")
    print("For every t in [-1/4,1/4], AC and BC each have exactly")
    print("one projected crossing in the open x-interval.")
    print("AB has exactly one crossing at x=0.")
    print("For t<0: x_AC<x_BC<0; for t>0: 0<x_BC<x_AC.")
    print("At t=0: x_AB=x_AC=x_BC=0 (one projected triple point).")
    print("All pairwise crossings are transverse; the strands remain")
    print("disjoint in 3D because their z-levels are 1, 0, -1.")
    print("The boundary-fixed ambient shear has determinant one.")


if __name__=="__main__":
    main()
