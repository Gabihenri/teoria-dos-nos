#!/usr/bin/env python3
"""AH.7.476: verify the cup cocycle on the full normal-form group law."""
MODELS = {
 "M1": {"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
        "a":(0,0,1,0),"x":(2,0,2,0),"y":(0,3,0,1)},
 "M2": {"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
        "a":(0,1,0,0),"x":(3,0,2,0),"y":(0,2,0,2)},
 "M3": {"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
        "a":(0,1,0,0),"x":(3,0,2,1),"y":(3,-2,2,-1)},
}
def mv(H,v):
    return tuple(sum(H[i][j]*v[j] for j in range(4)) for i in range(4))
def dot(x,v): return sum(i*j for i,j in zip(x,v))
def mul(H,a,g,h):
    v,e=g; w,d=h
    Hw=mv(H,w) if e else w
    return (tuple(v[i]+Hw[i]+(a[i] if e and d else 0) for i in range(4)),(e+d)%2)
def phi(x,p,g):
    v,e=g
    return dot(x,v)+e*p
def samples():
    vs=[(0,0,0,0)]
    for i in range(4):
        for q in (-2,-1,1,2):
            v=[0]*4; v[i]=q; vs.append(tuple(v))
    vs += [(1,1,0,0),(0,1,1,0),(1,0,0,1),(-1,1,0,1)]
    return [(v,e) for v in vs for e in (0,1)]
def main():
    S=samples()
    for name,d in MODELS.items():
        H,a,x,y=d["H"],d["a"],d["x"],d["y"]
        assert mv(H,a)==a
        assert mv(tuple(zip(*H)),x)==x
        assert mv(tuple(zip(*H)),y)==y
        assert dot(x,a)%2==dot(y,a)%2==0
        p,q=dot(x,a)//2,dot(y,a)//2
        # The multiplication law is associative on a broad deterministic test set.
        for g in S:
          for h in S:
            gh=mul(H,a,g,h)
            assert mul(H,a,gh,( (0,0,0,0),0))==gh
            assert phi(x,p,gh)==phi(x,p,g)+phi(x,p,h)
            assert phi(y,q,gh)==phi(y,q,g)+phi(y,q,h)
        for g in S:
          for h in S:
            for k in S:
              gh=mul(H,a,g,h); hk=mul(H,a,h,k)
              assert mul(H,a,gh,k)==mul(H,a,g,hk)
              # delta c(g,h,k)=c(h,k)-c(gh,k)+c(g,hk)-c(g,h)
              lhs=(phi(x,p,h)*phi(y,q,k)
                   -phi(x,p,gh)*phi(y,q,k)
                   +phi(x,p,g)*phi(y,q,hk)
                   -phi(x,p,g)*phi(y,q,h))
              assert lhs==0
        print(name,"PASS; normal-form samples",len(S),"triples",len(S)**3,
              "; p,q =",p,q)
    print("PASS: cocycle identity on tested normal forms; general identity follows from homomorphism laws.")

if __name__=="__main__": main()
