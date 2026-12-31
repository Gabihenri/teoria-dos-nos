#!/usr/bin/env python3
"""AH.7.484: evaluate the cup cocycle on genuine bar 2-cycles."""
DATA={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
       "a":(0,0,1,0),"x":(2,0,2,0),"y":(0,3,0,1),
       "comm":(6,0,2,-6,0,2)},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
       "a":(0,1,0,0),"x":(3,0,2,0),"y":(0,2,0,2),
       "comm":(6,0,6,-4,0,4)},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
       "a":(0,1,0,0),"x":(3,0,2,1),"y":(3,-2,2,-1),
       "comm":(-6,0,-6,4,2,-4)},
}
ZERO=((0,0,0,0),0)
def mv(H,v):
    return tuple(sum(H[i][j]*v[j] for j in range(4)) for i in range(4))
def dot(x,v): return sum(i*j for i,j in zip(x,v))
def mul(H,a,g,h):
    v,e=g; w,d=h
    Hw=mv(H,w) if e else w
    return (tuple(v[i]+Hw[i]+(a[i] if e and d else 0) for i in range(4)),(e+d)%2)
def inv(H,a,g):
    v,e=g
    z=tuple(v[i]+(a[i] if e else 0) for i in range(4))
    Hz=mv(H,z) if e else z
    return (tuple(-q for q in Hz),e)
def phi(x,p,z): return dot(x,z[0])+z[1]*p
def translation_generator(i):
    return (tuple(1 if k==i else 0 for k in range(4)),0)
def relator_commutator_cycle_value(H,a,x,y,p,q,i,j):
    ti=translation_generator(i); tj=translation_generator(j)
    ti_inv=inv(H,a,ti); tj_inv=inv(H,a,tj)
    word=(ti,tj,ti_inv,tj_inv)
    prefix=ZERO; value=0
    for letter in word:
        value += phi(x,p,prefix)*phi(y,q,letter)
        prefix=mul(H,a,prefix,letter)
    assert prefix==ZERO
    # The path-chain boundary is [ti]+[tj]+[ti^-1]+[tj^-1].
    # Subtract [ti|ti^-1] and [tj|tj^-1] to replace inverse
    # 1-simplices by their negatives and obtain a genuine 2-cycle.
    value -= phi(x,p,ti)*phi(y,q,ti_inv)
    value -= phi(x,p,tj)*phi(y,q,tj_inv)
    return value
def main():
    pairs=((0,1),(0,2),(0,3),(1,2),(1,3),(2,3))
    for name,d in DATA.items():
        H,a,x,y=d["H"],d["a"],d["x"],d["y"]
        assert mv(H,a)==a
        assert all(mv(H,mv(H,tuple(1 if i==j else 0 for i in range(4))))==tuple(1 if i==j else 0 for i in range(4)) for j in range(4))
        assert dot(x,a)%2==dot(y,a)%2==0
        p,q=dot(x,a)//2,dot(y,a)//2
        values=tuple(relator_commutator_cycle_value(H,a,x,y,p,q,i,j) for i,j in pairs)
        assert values==d["comm"],(name,values)
        print(name,"commutator-cycle cup evaluations",values)
    print("PASS: six genuine bar 2-cycle evaluations per model.")
    print("Conjugacy and square relator paths are not cycles individually; they are excluded.")
    print("Values are evaluations on explicit cycles, not yet coordinates in an H_2 basis.")
if __name__=="__main__": main()
