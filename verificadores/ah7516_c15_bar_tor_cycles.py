#!/usr/bin/env python3
"""AH.7.516: integral normalized bar 2-chains realizing the H1 2-torsion UCT cycles."""
MODELS={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),"a":(0,0,1,0),
       "torsion":(((1,0,0,0,0),(-1,0,1,0,0)),((0,1,0,0,0),(0,-1,0,3,0))),
       "chars":((0,0,0,0,1),(0,1,0,1,0),(1,0,0,0,0),(0,1,0,0,0)),
       "expected":((0,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0),(0,1,0,1,1,0,0,1,0,0,0,0,1,1,0,1))},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),"a":(0,1,0,0),
       "torsion":(((0,0,0,1,0),(0,1,0,-1,0)),),
       "chars":((1,0,0,0,0),(0,0,0,0,1),(0,0,0,1,0)),
       "expected":((0,0,0,0,0,1,0,1,1),)},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),"a":(0,1,0,0),
       "torsion":(((1,0,0,1,0),(-1,1,2,-1,0)),),
       "chars":((1,0,0,1,0),(1,0,0,1,1),(0,0,0,1,0)),
       "expected":((0,0,1,0,0,0,1,0,1),)},
}
ZERO=(0,0,0,0)
ID=(ZERO,0)
def addv(x,y): return tuple(a+b for a,b in zip(x,y))
def negv(x): return tuple(-a for a in x)
def mv(H,v): return tuple(sum(H[i][j]*v[j] for j in range(4)) for i in range(4))
def dot(x,v): return sum(a*b for a,b in zip(x,v))
def mul(H,a,g,h):
    v,e=g; w,d=h
    Hw=mv(H,w) if e else w
    return (addv(addv(v,Hw),a if e and d else ZERO),(e+d)%2)
def chi(c,g): return (dot(c[:4],g[0])+c[4]*g[1])%2
def T(v): return (v,0)
def basis_T(j):
    return T(tuple(1 if k==j else 0 for k in range(4)))
def word_chain(H,a,letters):
    """Path 2-chain P with boundary sum[letters]-[product]."""
    prefix=ID; out={}
    for letter in letters:
        if prefix!=ID and letter!=ID:
            out[(prefix,letter)]=out.get((prefix,letter),0)+1
        prefix=mul(H,a,prefix,letter)
    assert prefix==ID
    return out
def path_to_element(H,a,x):
    """2-chain E(x): boundary [x]-sum(v_j[T(e_j)] + eps[g])."""
    v,e=x
    steps=[]
    for j,n in enumerate(v):
        unit=tuple(1 if k==j else 0 for k in range(4))
        for _ in range(abs(n)):
            steps.append(T(unit if n>0 else negv(unit)))
    if e: steps.append((ZERO,1))
    prefix=ID; P={}
    for letter in steps:
        if prefix!=ID and letter!=ID:
            P[(prefix,letter)]=P.get((prefix,letter),0)+1
        prefix=mul(H,a,prefix,letter)
    assert prefix==x
    # E=-P plus Q_j=[T(e_j)|T(-e_j)] for each negative coordinate step.
    E={k:-v0 for k,v0 in P.items()}
    for j,n in enumerate(v):
        if n<0:
            u=tuple(1 if k==j else 0 for k in range(4))
            key=(T(u),T(negv(u)))
            E[key]=E.get(key,0)+(-n)
    return E
def chain_add(dst,src,scale=1):
    for k,v in src.items():
        dst[k]=dst.get(k,0)+scale*v
        if dst[k]==0: del dst[k]
def boundary(H,a,C):
    out={}
    for (g,h),coef in C.items():
        gh=mul(H,a,g,h)
        # normalized bar differential: [h]-[gh]+[g]
        for k,v in ((h,coef),(gh,-coef),(g,coef)):
            if k!=ID:
                out[k]=out.get(k,0)+v
                if out[k]==0: del out[k]
    return out
def relation_chain(H,a,kind,j=None):
    g=(ZERO,1)
    if kind=="square":
        letters=(g,g,T(negv(a)))
    else:
        u=tuple(1 if k==j else 0 for k in range(4))
        Hu=mv(H,u)
        # Rcomm: g T(e_j) g^{-1} T(-H e_j) = 1.
        # g^{-1}=T(-a)g in the chosen normal form.
        ginv=(negv(a),1)
        letters=(g,T(u),ginv,T(negv(Hu)))
    R=word_chain(H,a,letters)
    for letter in letters:
        chain_add(R,path_to_element(H,a,letter),-1)
    if kind=="square":
        return R
    # -Rcomm + square has boundary (H-I)e_j, with no square-relator term.
    S={}
    chain_add(S,R,-1)
    chain_add(S,relation_chain(H,a,"square"),1)
    return S
def eval_cup(C,alpha,beta):
    return sum(coef*chi(alpha,g)*chi(beta,h) for (g,h),coef in C.items())%2
def main():
    for name,d in MODELS.items():
        H,a=d["H"],d["a"]
        rels=[relation_chain(H,a,"translation",j) for j in range(4)]
        rels.append(relation_chain(H,a,"square"))
        for j,R in enumerate(rels):
            b=boundary(H,a,R)
            target={}
            if j<4:
                for k,n in enumerate(tuple(H[i][j]-(1 if i==j else 0) for i in range(4))):
                    if n: target[T(tuple(1 if m==k else 0 for m in range(4)))]=n
            else:
                for k,n in enumerate(negv(a)):
                    if n: target[T(tuple(1 if m==k else 0 for m in range(4)))]=n
                target[(ZERO,1)]=2
            assert b==target,(name,j,b,target)
        print(name,": four conjugation and one square relator chains verified.")
        for torsion_index,(c,z) in enumerate(d["torsion"]):
            C={}
            for j,n in enumerate(c):
                if n: chain_add(C,rels[j],n)
            b=boundary(H,a,C)
            target={}
            for j,n in enumerate(z):
                if n: target[T(tuple(1 if k==j else 0 for k in range(4)))]=2*n
            if z[4]: target[(ZERO,1)]=2*z[4]
            assert b==target,(name,b,target)
            assert all(n%2==0 for n in b.values())
            vals=tuple(eval_cup(C,alpha,beta) for alpha in d["chars"] for beta in d["chars"])
            assert vals==d["expected"][torsion_index],(name,torsion_index,vals,d["expected"][torsion_index])
            print(name,": Tor cycle from c =",c,"; boundary=2z verified.")
            print(name,": cup evaluation matrix flattened (row-major) =",vals)
    print("PASS: explicit integral normalized-bar chains have boundary 2z.")
    print("Their reductions mod 2 are cycles representing the UCT Tor contribution.")
if __name__=="__main__": main()
