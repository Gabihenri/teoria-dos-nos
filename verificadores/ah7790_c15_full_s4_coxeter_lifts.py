#!/usr/bin/env python3
"""AH.7.790-C15: full Coxeter S4 lift relations in auxiliary integral models."""
import importlib.util
from pathlib import Path
from itertools import product

def load(stem, filename):
    spec=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(filename))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
ah=load("ah751","ah7751_c15_liftable_pairing_isometries.py")
ext=load("ah757","ah7757_c15_finite_extension_factor_set.py")
V=list(product(range(2),repeat=3))
I3=tuple(tuple(int(i==j) for j in range(3)) for i in range(3))
I2=tuple(tuple(int(i==j) for j in range(2)) for i in range(2))
def compose(F,G): return lambda x:F(G(x))
def power(F,n):
    out=F
    for _ in range(n-1): out=compose(F,out)
    return out
def det2(A): return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def inv_unimodular(A):
    d=det2(A); assert abs(d)==1
    return ((A[1][1]//d,-A[0][1]//d),(-A[1][0]//d,A[0][0]//d))
def matvec(A,v,mod=None):
    x=tuple(sum(A[i][j]*v[j] for j in range(len(v))) for i in range(len(A)))
    return tuple(a%mod for a in x) if mod else x
def mm(A,B,mod=None):
    x=tuple(tuple(sum(A[i][r]*B[r][j] for r in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))
    return tuple(tuple(a%mod for a in row) for row in x) if mod else x
def addv(u,v): return tuple((a+b)%2 for a,b in zip(u,v))
def zadd(z,w): return ((z[0]+w[0])%2,(z[1]+w[1])%2,z[2]+w[2],z[3]+w[3])
def zsub(z,w): return ((z[0]-w[0])%2,(z[1]-w[1])%2,z[2]-w[2],z[3]-w[3])
def affine_pair(p):
    pts=((0,0),(1,0),(0,1),(1,1))
    q=pts[p[0]]; f1=pts[p[1]]; f2=pts[p[2]]
    P=((f1[0]^q[0],f2[0]^q[0]),(f1[1]^q[1],f2[1]^q[1]))
    A=((P[0][0],P[0][1],q[0]),(P[1][0],P[1][1],q[1]),(0,0,1))
    return A,P
def data(name,k):
    H,active,a=ah.MODELS[name]; m=2**k
    K=tuple(tuple(H[i][j]-int(i==j) for j in range(4)) for i in range(4))
    ncols=[]
    for j in active:
        col=tuple((m*K[i][j])//(m if i in active else 1) for i in range(4))
        assert all((m*K[i][j])%(m if i in active else 1)==0 for i in range(4))
        assert all(x%2==0 for x in col); ncols.append(tuple(x//2 for x in col))
    def det(A):
        a=[list(r) for r in A]; s=1; prev=1
        for p in range(3):
            if a[p][p]==0:
                q=next((i for i in range(p+1,4) if a[i][p]),None)
                if q is None:return 0
                a[p],a[q]=a[q],a[p]; s=-s
            x=a[p][p]
            for i in range(p+1,4):
                for j in range(p+1,4): a[i][j]=(a[i][j]*x-a[i][p]*a[p][j])//prev
            for i in range(p+1,4):a[i][p]=0
            prev=x
        return s*a[3][3]
    S=None
    from itertools import combinations
    for i,j in combinations(range(4),2):
        cols=(ncols[0],ncols[1],tuple(int(r==i) for r in range(4)),tuple(int(r==j) for r in range(4)))
        cand=tuple(tuple(cols[c][r] for c in range(4)) for r in range(4))
        if abs(det(cand))==1:S=cand;break
    assert S is not None
    # Inverse via integral adjugate (unimodular Gauss-Jordan).
    aug=[[float(S[i][j]) for j in range(4)]+[float(i==j) for j in range(4)] for i in range(4)]
    for j in range(4):
        p=next(i for i in range(j,4) if aug[i][j])
        aug[j],aug[p]=aug[p],aug[j]; q=aug[j][j]; aug[j]=[x/q for x in aug[j]]
        for i in range(4):
            if i!=j:
                q=aug[i][j]; aug[i]=[x-q*y for x,y in zip(aug[i],aug[j])]
    Sinv=tuple(tuple(int(round(x)) for x in row[4:]) for row in aug)
    qs=[]
    for q in (tuple(int(i==active[0]) for i in range(4)),tuple(int(i==active[1]) for i in range(4)),tuple(a[i]//(m if i in active else 1) for i in range(4))):
        qs.append(matvec(Sinv,q))
    assert matvec(Sinv,ncols[0])==(1,0,0,0)
    assert matvec(Sinv,ncols[1])==(0,1,0,0)
    return tuple(qs)
def f_uv(qs,u,v):
    out=(0,0,0,0)
    for i in range(3):
        if u[i] and v[i]:out=zadd(out,qs[i])
    if u[0] and v[2]:out=zadd(out,(1,0,0,0))
    if u[1] and v[2]:out=zadd(out,(0,1,0,0))
    return out
def mul(qs,x,y):
    u,z=x;v,w=y
    return addv(u,v),zadd(zadd(z,w),f_uv(qs,u,v))
def comm(qs,x,y):
    def inv(g):
        u,z=g;return u,zsub((0,0,0,0),zadd(z,f_uv(qs,u,u)))
    return mul(qs,mul(qs,mul(qs,inv(x),inv(y)),x),y)
def center_map(B,F,U,z):
    t=z[:2];f=z[2:];bt=matvec(B,t,2);ff=matvec(F,tuple(x%2 for x in f),2);uf=matvec(U,f)
    return ((bt[0]+ff[0])%2,(bt[1]+ff[1])%2,uf[0],uf[1])
def exact_lift(qs,A,B,U,F,tau):
    assert abs(det2(U))==1
    def C(z):return center_map(B,F,U,z)
    imgs=[]
    for i in range(3):
        e=tuple(int(j==i) for j in range(3)); Ae=matvec(A,e,2)
        diff=zsub(C(qs[i]),q_int(qs,Ae))
        assert diff[:2]==(0,0) and diff[2]%2==0 and diff[3]%2==0
        corr=(tau[2*i],tau[2*i+1],diff[2]//2,diff[3]//2)
        imgs.append((Ae,corr))
    def Phi(x):
        u,z=x;out=((0,0,0),(0,0,0,0))
        for i in range(3):
            if u[i]:out=mul(qs,out,imgs[i])
        return out[0],zadd(out[1],C(z))
    for i in range(3):
        e=tuple(int(j==i) for j in range(3))
        assert mul(qs,imgs[i],imgs[i])==((0,0,0),C(qs[i]))
    for (i,j),c in { (0,1):(0,0,0,0),(0,2):(1,0,0,0),(1,2):(0,1,0,0)}.items():
        ei=tuple(int(r==i) for r in range(3));ej=tuple(int(r==j) for r in range(3))
        assert comm(qs,imgs[i],imgs[j])==((0,0,0),C(c))
    return Phi
def q_int(qs,u):return f_uv(qs,u,u)
def generators():
    return [(tuple(int(j==i) for j in range(3)),(0,0,0,0)) for i in range(3)]+[((0,0,0),tuple(int(j==i) for j in range(4))) for i in range(4)]
GEN=generators()
def identity(F):return all(F(x)==x for x in GEN)
def equal_maps(F,G):return all(F(x)==G(x) for x in GEN)
def main():
    perms=[(1,0,2,3),(0,2,1,3),(0,1,3,2)] # s1=(12), s2=(23), s3=(34)
    cases=[("M1",k) for k in range(1,9)]+[("M2",k) for k in range(2,9)]+[("M3",k) for k in range(2,9)]
    taus=list(product(range(2),repeat=6))
    for name,k in cases:
        qs=data(name,k);qmod=ah.split_data(name,k)
        lifts=[]
        for p in perms:
            A,B=affine_pair(p)
            assert (A,B) in ah.ISO
            cand=ext.center_candidates(qmod,A,B)
            one=[]
            for U,F,_ in cand:
                for tau in taus:
                    L=exact_lift(qs,A,B,U,F,tau)
                    if identity(power(L,2)):one.append(L)
            lifts.append(one)
        s1,s2,s3=lifts
        assert all(lifts), (name,k,[len(x) for x in lifts])
        braid12=braid23=comm13=0
        total12=len(s1)*len(s2);total23=len(s2)*len(s3);total13=len(s1)*len(s3)
        for x in s1:
            for y in s2:
                if identity(power(compose(x,y),3)):braid12+=1
        for y in s2:
            for z in s3:
                if identity(power(compose(y,z),3)):braid23+=1
        for x in s1:
            for z in s3:
                if equal_maps(compose(x,z),compose(z,x)):comm13+=1
        triples=0
        for x in s1:
            for y in s2:
                if not identity(power(compose(x,y),3)):continue
                for z in s3:
                    if identity(power(compose(y,z),3)) and equal_maps(compose(x,z),compose(z,x)):
                        triples+=1
        print(f"{name}, k={k}: involutive lifts {[len(x) for x in lifts]}; "
              f"braid12={braid12}/{total12}; braid23={braid23}/{total23}; "
              f"commute13={comm13}/{total13}; complete Coxeter triples={triples}.")
    print("PASS: exact integral presentations and all enumerated Coxeter relations checked.")
    print("LIMIT: tested auxiliary models and the selected S4 image cases only;")
    print("no identification with the original C15 and no global extension splitting claim.")
if __name__=="__main__":main()
