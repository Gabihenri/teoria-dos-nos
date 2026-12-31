#!/usr/bin/env python3
"""AH.7.514: explicit F2-valued H1 cocycles and normalized cup cocycles."""
MODELS={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
       "a":(0,0,1,0),"integral":((0,0,0,0,1),(0,1,0,1,0)),
       "extra":((1,0,0,0,0),(0,1,0,0,0))},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
       "a":(0,1,0,0),"integral":((1,0,0,0,0),(0,0,0,0,1)),
       "extra":((0,0,0,1,0),)},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
       "a":(0,1,0,0),"integral":((1,0,0,1,0),(1,0,0,1,1)),
       "extra":((0,0,0,1,0),)},
}
ZERO=(0,0,0,0)
def mv(H,v):
    return tuple(sum(H[i][j]*v[j] for j in range(4)) for i in range(4))
def dot(x,v): return sum(a*b for a,b in zip(x,v))
def mul(H,a,g,h):
    v,e=g; w,d=h
    Hw=mv(H,w) if e else w
    return (tuple(v[i]+Hw[i]+(a[i] if e and d else 0) for i in range(4)),(e+d)%2)
def chi(c,g):
    return (dot(c[:4],g[0])+c[4]*g[1])%2
def samples():
    vs=[ZERO]
    for i in range(4):
        for k in (-2,-1,1,2):
            v=[0]*4; v[i]=k; vs.append(tuple(v))
    vs.extend([(1,1,0,0),(0,1,1,0),(1,0,0,1),(-1,1,0,1)])
    return [(v,e) for v in vs for e in (0,1)]
def main():
    S=samples()
    for name,d in MODELS.items():
        H,a=d["H"],d["a"]
        chars=d["integral"]+d["extra"]
        assert len(chars)==(4 if name=="M1" else 3)
        assert len(set(chars))==len(chars)
        for c in chars:
            mu=c[:4]
            for j in range(4):
                ej=tuple(1 if k==j else 0 for k in range(4))
                assert (dot(mu,mv(H,ej))-dot(mu,ej))%2==0
            assert dot(mu,a)%2==0
            for g in S:
                for h in S:
                    assert chi(c,mul(H,a,g,h))==(chi(c,g)+chi(c,h))%2
        for alpha in chars:
            for beta in chars:
                for g in S:
                    for h in S:
                        for k in S:
                            gh=mul(H,a,g,h)
                            hk=mul(H,a,h,k)
                            delta=(chi(alpha,h)*chi(beta,k)
                                   +chi(alpha,gh)*chi(beta,k)
                                   +chi(alpha,g)*chi(beta,hk)
                                   +chi(alpha,g)*chi(beta,h))%2
                            assert delta==0
        print(name,": H1(F2) basis size",len(chars),
              "; integral reductions",len(d["integral"]),
              "; additional classes",len(d["extra"]),
              "; cup cocycles verified",len(chars)**2)
    print("PASS: characters satisfy affine relations and every normalized cup cocycle identity.")
if __name__=="__main__": main()
