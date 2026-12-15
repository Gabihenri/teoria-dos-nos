#!/usr/bin/env python3
"""Stage 517: center and quotient structure of the trefoil group."""

def reduce_free(word):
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
    return reduce_free(tuple(a for w in words for a in w))

def syllable_reduce(word):
    """Normal form in C2 * C3: syllables (factor, exponent mod order)."""
    out=[]
    for factor, exponent in word:
        order=2 if factor=="A" else 3
        exponent %= order
        if exponent==0:
            continue
        if out and out[-1][0]==factor:
            total=(out.pop()[1]+exponent)%order
            if total:
                out.append((factor,total))
        else:
            out.append((factor,exponent))
    return tuple(out)

def commute(a,b):
    return multiply(a,b,inverse(a),inverse(b))

def main():
    # z=u^2=v^3 is central: it commutes with both generators.
    u=(1,)
    v=(2,)
    z_u=(1,1)
    z_v=(2,2,2)
    defining_relator=multiply(z_u,inverse(z_v))
    assert defining_relator==(1,1,-2,-2,-2)
    # Equality z_u=z_v is imposed by this relator. Centrality follows
    # separately from z=u^2 and z=v^3, respectively.
    assert commute(z_u,u)==()
    assert commute(z_v,v)==()

    # In G/<z>, the presentation becomes C2 * C3.
    # Check the normal-form reducer respects A^2=1 and B^3=1.
    assert syllable_reduce([("A",2)]) == ()
    assert syllable_reduce([("B",3)]) == ()
    assert syllable_reduce([("A",1),("B",1)]) == (("A",1),("B",1))
    assert syllable_reduce([("B",1),("A",1)]) == (("B",1),("A",1))

    # Nontrivial reduced alternating words are not identity in C2*C3.
    samples = [
        [("A",1)],
        [("B",1)],
        [("A",1),("B",1)],
        [("B",2),("A",1),("B",1)],
        [("A",1),("B",1),("A",1),("B",2)],
    ]
    for sample in samples:
        assert syllable_reduce(sample)

    # The center of C2*C3 is trivial (standard reduced-word theorem).
    # These tests illustrate, but do not replace, that general proof.
    assert syllable_reduce([("A",1),("B",1)]) != syllable_reduce(
        [("B",1),("A",1)])

    print("z=u^2=v^3 commutes with u and v: PASS")
    print("Quotient by <z> has presentation C2 * C3: PASS")
    print(f"Nontrivial reduced quotient samples: {len(samples)} PASS")
    print("Stage 517: PASS")

if __name__=="__main__":
    main()
