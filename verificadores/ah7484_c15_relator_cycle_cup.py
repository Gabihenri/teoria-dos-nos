#!/usr/bin/env python3
"""AH.7.484: evaluate the global cup cocycle on presentation relator 2-cycles."""
DATA={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
       "a":(0,0,1,0),"x":(2,0,2,0),"y":(0,3,0,1),
       "comm":(6,0,2,-6,0,2),"conj":(0,3,0,1),"square":0},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
       "a":(0,1,0,0),"x":(3,0,2,0),"y":(0,2,0,2),
       "comm":(6,0,6,-4,0,4),"conj":(-3,0,-2,0),"square":0},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
       "a":(0,1,0,0),"x":(3,0,2,1),"y":(3,-2,2,-1),
       "comm":(-15,-13,-14,0,3,-7),"conj":(-6,0,-2,2),"square":0},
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
def relator_cycle_value(H,a,x,y,p,q,word):
    # Bar 2-chain sum [prefix | next-letter], with boundary zero
    # because the word evaluates to the identity.
    prefix=ZERO; value=0
    for letter in word:
        value += phi(x,p,prefix)*phi(y,q,letter)
        prefix=mul(H,a,prefix,letter)
    assert prefix==ZERO
    return value
def main():
    for name,d in DATA.items():
        H,a,x,y=d["H"],d["a"],d["x"],d["y"]
        assert mv(H,a)==a
        assert all(mv(H,mv(H,tuple(1 if i==j else 0 for i in range(4))))==tuple(1 if i==j else 0 for i in range(4)) for j in range(4))
        p,q=dot(x,a)//2,dot(y,a)//2
        assert dot(x,a)%2==dot(y,a)%2==0
        t=[((1 if i==j else 0 for i in range(4)),0) for j in range(4)]
        t=[(tuple(v),e) for v,e in t]
        ti=[inv(H,a,z) for z in t]
        g=((0,0,0,0),1); gi=inv(H,a,g)
        comm=[]; conj=[]
        for i in range(4):
            for j in range(i+1,4):
                comm.append(relator_cycle_value(H,a,x,y,p,q,[t[i],t[j],ti[i],ti[j]]))
        for j in range(4):
            negHe=tuple(-v for v in mv(H,t[j][0]))
            conj.append(relator_cycle_value(H,a,x,y,p,q,[g,t[j],gi,(negHe,0)]))
        square=relator_cycle_value(H,a,x,y,p,q,[g,g,(tuple(-v for v in a),0)])
        assert tuple(comm)==d["comm"],(name,comm)
        assert tuple(conj)==d["conj"],(name,conj)
        assert square==d["square"],(name,square)
        print(name,"commutator 2-cycle values",tuple(comm))
        print(name,"conjugacy 2-cycle values",tuple(conj))
        print(name,"square-relation 2-cycle value",square)
    print("PASS: exact bar-chain evaluations on all listed presentation relators.")
    print("These are cocycle evaluations on explicit 2-cycles, not yet coordinates in an H_2 basis.")
if __name__=="__main__": main()
