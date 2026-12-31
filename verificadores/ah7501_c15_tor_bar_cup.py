#!/usr/bin/env python3
"""AH.7.501: explicit bar 2-chains for Tor(H1,F2) and cup evaluations."""
MODELS={
 "M1":{
  "H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
  "a":(0,0,1,0),"x":(2,0,2,0),"y":(0,3,0,1),
  "q_vectors":((1,0,0,0),(0,1,0,0)),
  "expected_values":(0,3),
  "expected_parities":(0,1),
  "parity_rows":(0,1),
 },
 "M2":{
  "H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
  "a":(0,1,0,0),"x":(3,0,2,0),"y":(0,2,0,2),
  "q_vectors":((0,0,0,1),),
  "expected_values":(0,),
  "expected_parities":(0,),
  "parity_rows":(3,),
 },
 "M3":{
  "H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
  "a":(0,1,0,0),"x":(3,0,2,1),"y":(3,-2,2,-1),
  "q_vectors":((1,0,0,1),),
  "expected_values":(-24,),
  "expected_parities":(0,),
  "parity_rows":(0,),
 },
}
ZERO=(0,0,0,0)
IDENTITY=(ZERO,0)
def add(u,v): return tuple(u[i]+v[i] for i in range(4))
def neg(v): return tuple(-z for z in v)
def mv(H,v): return tuple(sum(H[i][j]*v[j] for j in range(4)) for i in range(4))
def tr(v): return (tuple(v),0)
def mul(H,a,g,h):
    v,e=g; w,d=h
    Hw=mv(H,w) if e else w
    return (tuple(v[i]+Hw[i]+(a[i] if e and d else 0) for i in range(4)),(e+d)%2)
def dot(u,v): return sum(x*y for x,y in zip(u,v))
def phi(u,p,g): return dot(u,g[0])+g[1]*p
def append_chain(dst,src,scale=1):
    dst.extend((scale*c,pair) for c,pair in src)
def relator_chain(H,a,j):
    ej=tuple(1 if i==j else 0 for i in range(4))
    Hej=mv(H,ej)
    g=(ZERO,1); ginv=(neg(a),1)
    word=(g,tr(ej),ginv,tr(neg(Hej)))
    pref=IDENTITY; chain=[]
    for letter in word:
        chain.append((1,(pref,letter)))
        pref=mul(H,a,pref,letter)
    assert pref==IDENTITY
    # Replace [g^-1] and [T(-He_j)] by the negatives of their
    # positive-generator classes, using boundaries of inverse pairs.
    chain.extend(((-1,(ginv,g)),(-1,(tr(neg(Hej)),tr(Hej)))))
    return chain
def path_chain(vectors):
    pref=ZERO; chain=[]
    for v in vectors:
        chain.append((1,(tr(pref),tr(v))))
        pref=add(pref,v)
    return chain
def Q_chain(v):
    letters=[]
    for i,n in enumerate(v):
        ei=tuple(1 if j==i else 0 for j in range(4))
        letter=ei if n>0 else neg(ei)
        letters.extend([letter]*abs(n))
    chain=path_chain(letters)
    chain=[(-c,pair) for c,pair in chain]
    for i,n in enumerate(v):
        if n<0:
            ei=tuple(1 if j==i else 0 for j in range(4))
            chain.append((1,(tr(neg(ei)),tr(ei))))
    return chain
def build_tor_chain(H,a,q):
    indices=[j for j,n in enumerate(q) if n>0]
    vlist=[tuple(1 if i==j else 0 for i in range(4)) for j in indices]
    Hlist=[mv(H,v) for v in vlist]
    Hq=mv(H,q)
    chain=[]
    for j in indices: append_chain(chain,relator_chain(H,a,j))
    # Convert sums of translation symbols into the coordinate 1-chain 2z.
    append_chain(chain,path_chain(vlist),-1)
    append_chain(chain,Q_chain(q),-1)
    append_chain(chain,path_chain(Hlist),1)
    append_chain(chain,Q_chain(Hq),1)
    z=tuple((q[i]-Hq[i])//2 for i in range(4))
    assert all((q[i]-Hq[i])%2==0 for i in range(4))
    return z,chain
def boundary_pair(H,a,pair):
    p,s=pair; ps=mul(H,a,p,s); out={}
    for g,c in ((s,1),(ps,-1),(p,1)):
        if g!=IDENTITY: out[g]=out.get(g,0)+c
    return {g:c for g,c in out.items() if c}
def boundary(H,a,chain):
    out={}
    for coeff,pair in chain:
        for g,c in boundary_pair(H,a,pair).items():
            out[g]=out.get(g,0)+coeff*c
    return {g:c for g,c in out.items() if c}
def expected_boundary(z):
    out={}
    for i,n in enumerate(z):
        if n:
            ei=tuple(1 if j==i else 0 for j in range(4))
            out[tr(ei)]=2*n
    return out
def evaluate(x,y,a,chain):
    p=dot(x,a)//2; q=dot(y,a)//2
    return sum(c*phi(x,p,g)*phi(y,q,h) for c,(g,h) in chain)
def main():
    for name,d in MODELS.items():
        H,a,x,y=d["H"],d["a"],d["x"],d["y"]
        assert mv(H,a)==a and dot(x,a)%2==dot(y,a)%2==0
        values=[]
        for qvec,row in zip(d["q_vectors"],d["parity_rows"]):
            z,chain=build_tor_chain(H,a,qvec)
            assert boundary(H,a,chain)==expected_boundary(z)
            # The relation matrix has even entries in the indicated row,
            # while z has an odd entry there; hence z is not a relation.
            Arow=tuple(H[row][j]-(1 if row==j else 0) for j in range(4))+(-a[row],)
            assert all(v%2==0 for v in Arow)
            assert z[row]%2==1
            value=evaluate(x,y,a,chain)
            values.append(value)
            print(name,"q =",qvec,"z =",z,"bar-chain terms =",len(chain),
                  "boundary = 2z","cup evaluation =",value)
        assert tuple(values)==d["expected_values"],(name,values)
        assert tuple(v%2 for v in values)==d["expected_parities"]
    print("PASS: explicit bar chains represent a basis of Tor(H1,F2);")
    print("the torsion component is nonzero in M1 and zero in M2/M3.")
if __name__=="__main__": main()
