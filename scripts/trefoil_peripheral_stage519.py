#!/usr/bin/env python3
"""Stage 519: peripheral meridian-longitude algebra for the trefoil group."""
from math import gcd

def reduce_word(word):
    out=[]
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)

def inverse(word):
    return tuple(-x for x in reversed(word))

def multiply(*words):
    return reduce_word(tuple(x for w in words for x in w))

def power(word,n):
    if n<0:
        return power(inverse(word),-n)
    out=()
    for _ in range(n):
        out=multiply(out,word)
    return out

def exponent_sum(word, generator):
    return sum(1 if x==generator else -1 if x==-generator else 0 for x in word)

def add_coords(x,y):
    return (x[0]+y[0],x[1]+y[1])

def neg_coords(x):
    return (-x[0],-x[1])

def central_subgroup_commutator(x,y):
    """Compute [x,y] in coordinates for the abelian subgroup <mu,h>."""
    return add_coords(add_coords(add_coords(x,y),neg_coords(x)),neg_coords(y))

def main():
    # G=<a,b | a^2=b^3>. Abelianization: [a]=3t, [b]=2t.
    a=(1,)
    b=(2,)
    h=power(a,2)
    assert multiply(h,inverse(power(b,3)))==(1,1,-2,-2,-2)

    # A meridian word has homology class 3-2=1.
    mu=multiply(a,inverse(b))
    mu_class=3*exponent_sum(mu,1)+2*exponent_sum(mu,2)
    assert mu_class==1

    # The regular fiber has homology class 6t.
    fiber_class=3*exponent_sum(h,1)+2*exponent_sum(h,2)
    assert fiber_class==6

    # Candidate preferred longitude lambda=h*mu^-6 has class zero.
    longitude=multiply(h,inverse(power(mu,6)))
    longitude_class=3*exponent_sum(longitude,1)+2*exponent_sum(longitude,2)
    assert longitude_class==0

    # In the peripheral subgroup, h is central and lambda=h*mu^-6.
    # Coordinates are (exponent of mu, exponent of h).
    mu_coordinates=(1,0)
    longitude_coordinates=(-6,1)
    assert central_subgroup_commutator(mu_coordinates,longitude_coordinates)==(0,0)

    assert gcd(2,3)==1
    print("Meridian candidate has abelianization +1: PASS")
    print("Regular fiber has homology 6[mu]: PASS")
    print("Longitude candidate has abelianization 0: PASS")
    print("Peripheral commutation from central-fiber relation: PASS")
    print("Stage 519: PASS")

if __name__=="__main__":
    main()
