#!/usr/bin/env python3
"""Stage 516: explicit Tietze transformations between trefoil presentations."""
from collections import deque

def reduce_word(word):
    out=[]
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)

def inverse(word):
    return tuple(-x for x in reversed(word))

def multiply(*words):
    return reduce_word(tuple(x for w in words for x in w))

def replace_braid_relations(word):
    rules = (
        ((1,2,1),(2,1,2)),
        ((2,1,2),(1,2,1)),
        ((-1,-2,-1),(-2,-1,-2)),
        ((-2,-1,-2),(-1,-2,-1)),
    )
    for pattern, replacement in rules:
        for i in range(len(word)-2):
            if word[i:i+3] == pattern:
                yield reduce_word(word[:i] + replacement + word[i+3:])

def braid_equivalent_to_identity(word, limit=100000):
    pending=deque([reduce_word(word)])
    seen={pending[0]}
    while pending and len(seen)<=limit:
        current=pending.popleft()
        if not current:
            return True, len(seen)
        for nxt in replace_braid_relations(current):
            if nxt not in seen:
                seen.add(nxt)
                pending.append(nxt)
    return False, len(seen)

def main():
    # B3 generators x,y with xyx=yxy.
    x=(1,0,2)
    y=(0,2,1)
    assert x != y

    # Tietze substitution: u=xyx, v=xy.
    # Inverse substitution: x=v^-1 u, y=u^-1 v^2.
    # Encode u=1, v=2 in the target free group.
    x_in_uv=(-2,1)
    y_in_uv=(-1,2,2)

    # The braid relator xyx(yxy)^-1 maps to u v^-3 u.
    braid_rel=multiply((1,2,1), inverse((2,1,2)))
    mapped=[]
    for letter in braid_rel:
        mapped.append(x_in_uv if letter==1 else inverse(x_in_uv)
                      if letter==-1 else y_in_uv if letter==2
                      else inverse(y_in_uv))
    mapped=reduce_word(tuple(a for word in mapped for a in word))
    assert mapped==(1,-2,-2,-2,1)

    # In <u,v | u^2=v^3>, v^-3=u^-2, hence u v^-3 u=1.
    assert multiply((1,),(-1,-1), (1,)) == ()

    # Conversely, u^2 v^-3 maps under u=xyx, v=xy.
    # Reduce it using the braid relation xyx=yxy and inverses.
    u=(1,2,1)
    v=(1,2)
    converse=multiply(u,u,inverse(multiply(v,v,v)))
    ok, explored=braid_equivalent_to_identity(converse)
    assert ok, (converse, explored)

    # Abelianization of <u,v | u^2=v^3> is Z:
    # relation 2u-3v=0, with gcd(2,3)=1.
    assert __import__("math").gcd(2,3)==1

    print("Tietze substitutions x=v^-1u, y=u^-1v^2: PASS")
    print("Braid relator maps to u v^-3 u: PASS")
    print("Converse relator reduces using braid relation: PASS")
    print(f"Braid rewrite states explored: {explored}")
    print("Abelianization of <u,v | u^2=v^3>: Z")
    print("Stage 516: PASS")

if __name__=="__main__":
    main()
