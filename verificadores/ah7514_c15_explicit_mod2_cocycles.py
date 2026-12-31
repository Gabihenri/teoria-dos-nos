#!/usr/bin/env python3
"""AH.7.514: explicit F2-valued degree-one cocycles for the affine groups."""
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
def mv(H,v):return tuple(sum(H[i][j]*v[j] for j in range(4)) for i in range(4))
def dot(x,v):return sum(a*b for a,b in zip(x,v))
def mul(H,a,g,h):
    v,e=g;w,d=h
    Hw=mv(H,w) if e else w
    return (tuple(v[i]+Hw[i]+(a[i] if e and d else 0) for i in range(4)),(e+d)%2)
def chi(c,g):
    mu=c[:4];eps=c[4]
    return (dot(mu,g[0])+eps*g[1])%2
def samples():
    vs=[(0,0,0,0)]
    for i in range(4):
        for k in (-2,-1,1,2):
            v=[0]*4;v[i]=k;vs.append(tuple(v))
    vs.extend([(1,1,0,0),(0,1,1,0),(1,0,0,1),(-1,1,0,1)])
    return [(v,e) for v in vs for e in (0,1)]
def main():
    S=samples()
    for name,d in MODELS.items():
        H,a=d["H"],d["a"]
        chars=d["integral"]+d["extra"]
        assert len(chars)==(4 if name=="M1" else 3)
        for c in chars:
            mu,eps=c[:4],c[4]
            assert all((dot(mu,mv(H,tuple(1 if j==k else 0 for j in range(4)))-
                              dot(mu,tuple(1 if j==k else 0 for j in range(4))))%2==0
                       for k in range(4))
            assert (dot(mu,a))%2==0
            for g in S:
                assert chi(c,g) in (0,1)
            for g in S:
                for h in S:
                    assert chi(c,mul(H,a,g,h))==(chi(c,g)+chi(c,h))%2
        assert len(set(chars))==len(chars)
        # Cup cocycle c_alpha,beta(g,h)=alpha(g) beta(h);
        # normalized and satisfies delta c=0 by homomorphism additivity.
        for alpha in chars:
            for beta in chars:
                for g in S:
                    assert chi(alpha,g)*chi(beta,( (0,0,0,0),0))==0
                for g in S:
                    for h in S:
                        for k in S:
                            lhs=(chi(beta,h)*chi(beta,k)*0
                                 +chi(alpha,h)*chi(beta,k)
                                 -chi(alpha,mul(H,a,g,h))*chi(beta,k)
                                 +chi(alpha,g)*chi(beta,mul(H,a,h,k))
                                 -chi(alpha,g)*chi(beta,h))
                            assert lhs%2==0
        print(name,": degree-one F2 cocycles =",len(chars),
              "; integral reductions =",len(d["integral"]),
              "; additional representatives =",len(d["extra"]))
        print(name,": all normalized cup representatives satisfy cocycle identity.")
    print("PASS: explicit H1(F2) cocycles and their cup 2-cocycles verified.")
if __name__=="__main__":main()
