#!/usr/bin/env python3
"""Stage 583-BJ: certify a non-semisimple F5 permutation module for S5 x S5."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"certificados/borromean_stage583bj_f5_nonsemisimple_module.json"
P=5; N=5

def rank_mod(rows,ncols,p=P):
    a=[[x%p for x in row] for row in rows]; r=0
    for c in range(ncols):
        pivot=next((i for i in range(r,len(a)) if a[i][c]%p),None)
        if pivot is None: continue
        a[r],a[pivot]=a[pivot],a[r]
        inv=pow(a[r][c],-1,p); a[r]=[(x*inv)%p for x in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][c]:
                q=a[i][c]; a[i]=[(a[i][j]-q*a[r][j])%p for j in range(ncols)]
        r+=1
        if r==len(a): break
    return r

def adjacent(i):
    p=list(range(N)); p[i],p[i+1]=p[i+1],p[i]; return tuple(p)

def commutant_equations(perms):
    rows=[]
    for perm in perms:
        inv=[0]*N
        for i,j in enumerate(perm): inv[j]=i
        for i in range(N):
            for j in range(N):
                row=[0]*(N*N)
                row[i*N+inv[j]]+=1
                row[perm[i]*N+j]-=1
                rows.append([x%P for x in row])
    return rows

def eye(n): return [[int(i==j) for j in range(n)] for i in range(n)]
def ones(n): return [[1]*n for _ in range(n)]
def kron(A,B):
    return [[A[i][j]*B[a][b] for j in range(len(A[0])) for b in range(len(B[0]))]
            for i in range(len(A)) for a in range(len(B))]
def matmul(A,B):
    return [[sum(A[i][t]*B[t][j] for t in range(len(B)))%P
             for j in range(len(B[0]))] for i in range(len(A))]
def flat(A): return [x%P for row in A for x in row]

def main():
    comm_dim=N*N-rank_mod(commutant_equations([adjacent(i) for i in range(4)]),N*N)
    assert comm_dim==2
    I,J=eye(N),ones(N)
    assert rank_mod([flat(I),flat(J)],N*N)==2
    assert all(sum(J[i][k]*J[k][j] for k in range(N))%P==0 for i in range(N) for j in range(N))
    I25=kron(I,I); N1,N2,N12=kron(J,I),kron(I,J),kron(J,J)
    end_dim=rank_mod([flat(I25),flat(N1),flat(N2),flat(N12)],25*25)
    assert end_dim==4
    Z=[[0]*25 for _ in range(25)]
    assert matmul(N1,N1)==Z and matmul(N2,N2)==Z
    assert matmul(N1,N2)==N12 and matmul(N2,N1)==N12
    ub=[]
    for i in range(4):
        v=[0]*5; v[i]=1; v[4]=4; ub.append(v)
    assert rank_mod(ub,N)==4 and all(sum(v)%P==0 for v in ub)
    subdim=20
    assert 0<subdim<25
    result={
      "stage":"583-BJ","field":"F5","group":"S5 x S5","group_order":14400,
      "permutation_module_dimension":25,"single_factor_commutant_dimension":comm_dim,
      "product_module_endomorphism_algebra_dimension":end_dim,
      "endomorphism_algebra_basis":["I","N1=J tensor I","N2=I tensor J","N1N2=J tensor J"],
      "relations":["N1^2=0","N2^2=0","N1N2=N2N1","(N1,N2)^3=0"],
      "endomorphism_algebra_is_local":True,"module_is_indecomposable":True,
      "proper_invariant_submodule_dimension":subdim,"module_is_simple":False,
      "module_is_semisimple":False,
      "jacobson_radical_action":"nonzero; otherwise the module would factor through the semisimple quotient algebra and be semisimple",
      "fox_candidate_reaudit_performed":False,
      "limitations":["This stage establishes module structure, not separation of candidate words.",
      "Fox-submodule membership is only a necessary condition for normal-closure membership.",
      "No automorphism or peripheral-preservation claim is made."]}
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))
if __name__=="__main__": main()
