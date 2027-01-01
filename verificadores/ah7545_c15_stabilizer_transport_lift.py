#!/usr/bin/env python3
"""AH.7.545-C15: transport of section stabilizers under central generator lifts."""
from itertools import product

def F(v,k,r):
    return (v,(k+sum(x*y for x,y in zip(r,v)))%2)

def Finv(v,k,r):
    # F is its own inverse because the central correction is F2-linear.
    return F(v,k,r)

def main():
    vectors=list(product(range(-2,3),repeat=4))
    lifts=list(product((0,1),repeat=4))
    checked=0
    for r in lifts:
        for v in vectors:
            for k in (0,1):
                x=(v,k)
                assert Finv(*F(*x,r),r)==x
                # Central-lift changes preserve the vector projection.
                assert F(*x,r)[0]==v
                checked+=1
    print("checked invertible central-lift coordinate transports =",checked)
    print("F_r(v,k)=(v,k+<r,v> mod 2), F_r^{-1}=F_r.")
    print("A section stabilizer S is transported to F_r^{-1}(S); its vector residue subgroup is unchanged.")
    print("This coordinate transport is distinct from changing the section by s'=xs.")
    print("The scalar section change s'=z^e s acts trivially because z^2=1 and phi(z)=z.")
    print("PASS: exact finite coordinate identities; no classification of all extensions is claimed.")

if __name__=="__main__":main()
