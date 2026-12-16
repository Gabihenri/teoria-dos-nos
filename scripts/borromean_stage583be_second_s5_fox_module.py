#!/usr/bin/env python3
"""Stage 583-BE: Fox module obstruction over a second nonabelian S5 quotient."""
import json
import itertools
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
INPUT=ROOT/"stage583be_inputs.txt"
OUT=ROOT/"certificados/borromean_stage583be_second_s5_fox_module.json"
RELATORS=[
 (2,-3,-2,3,1,-3,2,3,-2,-1),
 (3,-1,-3,1,2,-1,3,1,-3,-2),
 (1,-2,-1,2,3,-2,1,2,-1,-3),
]
# A verified epimorphism G_Borromean -> S5. Permutations are images of 0..4.
GENERATOR_IMAGES=[
 (0,1,2,4,3),
 (0,2,1,3,4),
 (1,2,3,0,4),
]
PRIMES=[2,3,5,7,11]

def build_group():
    perms=list(itertools.permutations(range(5)))
    index={p:i for i,p in enumerate(perms)}
    n=len(perms)
    comp=[[0]*n for _ in range(n)]
    inv=[0]*n
    for i,p in enumerate(perms):
        pinv=[0]*5
        for k,v in enumerate(p): pinv[v]=k
        inv[i]=index[tuple(pinv)]
        for j,q in enumerate(perms):
            comp[i][j]=index[tuple(p[q[k]] for k in range(5))]
    return perms,index,comp,inv

def eval_word(word,images,comp,inv):
    value=0
    for letter in word:
        g=images[abs(letter)-1]
        value=comp[value][g if letter>0 else inv[g]]
    return value

def read_candidates():
    tokens=iter(INPUT.read_text().split())
    n=int(next(tokens)); out={}
    for _ in range(n):
        key=(int(next(tokens)),int(next(tokens)))
        words=[]
        for _j in range(3):
            m=int(next(tokens)); words.append(tuple(int(next(tokens)) for _ in range(m)))
        assert key not in out
        out[key]=words
    try: next(tokens); raise AssertionError("trailing input")
    except StopIteration: pass
    assert len(out)==612
    assert sorted(k[0] for k in out)==[0]*204+[1]*204+[2]*204
    return out

def fox_vector(word,images,comp,inv,n):
    # Left Fox derivatives: d(uv)=d(u)+rho(u)d(v).
    v=[0]*(3*n); prefix=0
    for letter in word:
        j=abs(letter)-1
        if letter>0:
            v[j*n+prefix]+=1
            g=images[j]
        else:
            g=inv[images[j]]
            v[j*n+comp[prefix][g]]-=1
        prefix=comp[prefix][g]
    return v

def translated_rows(relators,images,comp,inv,n):
    # If w is in the normal closure and rho(relators)=1, its Fox vector
    # is in the F_p-span of all left translates rho(g)*dR_i.
    rows=[]
    for rel in relators:
        base=fox_vector(rel,images,comp,inv,n)
        for g in range(n):
            row=[0]*(3*n)
            for block in range(3):
                off=block*n
                for h,value in enumerate(base[off:off+n]):
                    if value:
                        row[off+comp[g][h]]+=value
            rows.append(row)
    return rows

def reduce_basis(rows,p,D,reverse=False):
    basis={}
    cols=range(D-1,-1,-1) if reverse else range(D)
    cols=list(cols)
    for row in rows:
        v=[x%p for x in row]
        for col in cols:
            if v[col] and col in basis:
                q=v[col]
                b=basis[col]
                for j in cols:
                    if j==col: v[j]=0
                    elif b[j]: v[j]=(v[j]-q*b[j])%p
        pivot=next((j for j in cols if v[j]),None)
        if pivot is not None:
            scale=pow(v[pivot],-1,p)
            v=[(x*scale)%p for x in v]
            basis[pivot]=v
    return basis

def in_span(basis,vector,p,D,reverse=False):
    v=[x%p for x in vector]
    cols=range(D-1,-1,-1) if reverse else range(D)
    for col in cols:
        if v[col] and col in basis:
            q=v[col]; b=basis[col]
            for j in cols:
                if j==col: v[j]=0
                elif b[j]: v[j]=(v[j]-q*b[j])%p
    return not any(v)


def dense_basis(rows,p,D):
    # Independent matrix-oriented elimination: pivot rows are stored in
    # increasing column order, with elimination below each pivot.
    matrix=[[x%p for x in row] for row in rows]
    pivot_cols=[]; pivot_row=0
    for col in range(D):
        chosen=next((i for i in range(pivot_row,len(matrix)) if matrix[i][col]),None)
        if chosen is None: continue
        matrix[pivot_row],matrix[chosen]=matrix[chosen],matrix[pivot_row]
        scale=pow(matrix[pivot_row][col],-1,p)
        matrix[pivot_row]=[(x*scale)%p for x in matrix[pivot_row]]
        for i in range(pivot_row+1,len(matrix)):
            q=matrix[i][col]
            if q:
                matrix[i]=[(matrix[i][j]-q*matrix[pivot_row][j])%p for j in range(D)]
        pivot_cols.append(col); pivot_row+=1
        if pivot_row==len(matrix): break
    return {col:matrix[i] for i,col in enumerate(pivot_cols)}

def dense_member(basis,vector,p,D):
    v=[x%p for x in vector]
    for col,row in basis.items():
        q=v[col]
        if q:
            v=[(v[j]-q*row[j])%p for j in range(D)]
    return not any(v)

def check_fox_fundamental_identity(word,images,comp,inv,n):
    deriv=fox_vector(word,images,comp,inv,n)
    endpoint=eval_word(word,images,comp,inv)
    lhs=[0]*n
    for j,g in enumerate(images):
        for h,value in enumerate(deriv[j*n:(j+1)*n]):
            if value:
                lhs[comp[h][g]]+=value
                lhs[h]-=value
    rhs=[0]*n
    rhs[endpoint]+=1; rhs[0]-=1
    assert lhs==rhs, (word,endpoint,lhs,rhs)

def main():
    perms,index,comp,inv=build_group()
    n=len(perms); D=3*n
    images=[index[p] for p in GENERATOR_IMAGES]
    relator_images=[eval_word(w,images,comp,inv) for w in RELATORS]
    assert relator_images==[0,0,0], relator_images
    # Prove that the generator images generate all 120 elements.
    gens=images+[inv[x] for x in images]
    generated={0}; queue=[0]
    while queue:
        x=queue.pop()
        for g in gens:
            y=comp[x][g]
            if y not in generated: generated.add(y); queue.append(y)
    assert len(generated)==120, len(generated)

    candidates=read_candidates()
    # Verify every candidate relator image is in ker(rho), and check the
    # fundamental Fox identity independently in the group algebra.
    fox_identity_checks=0
    for rel in RELATORS:
        check_fox_fundamental_identity(rel,images,comp,inv,n)
        fox_identity_checks+=1
    for words in candidates.values():
        for word in words:
            assert eval_word(word,images,comp,inv)==0
            check_fox_fundamental_identity(word,images,comp,inv,n)
            fox_identity_checks+=1
    prime_results=[]; all_witnesses={}
    for p in PRIMES:
        rows=translated_rows(RELATORS,images,comp,inv,n)
        low=reduce_basis(rows,p,D,False)
        high=reduce_basis(rows,p,D,True)
        dense=dense_basis(rows,p,D)
        assert len(low)==len(high)==len(dense), (p,len(low),len(high),len(dense))
        witnesses=[]; survivor_keys=[]
        for key,words in sorted(candidates.items()):
            failed=None
            for j,word in enumerate(words,1):
                v=fox_vector(word,images,comp,inv,n)
                a=in_span(low,v,p,D,False)
                b=in_span(high,v,p,D,True)
                d=dense_member(dense,v,p,D)
                assert a==b==d, (p,key,j)
                if not a:
                    failed={"pattern_index":key[0],"candidate_index_in_stage582":key[1],
                            "relator":f"R{j}","fox_vector":v}
                    break
            if failed: witnesses.append(failed)
            else: survivor_keys.append(key)
        all_witnesses[str(p)]=witnesses
        prime_results.append({"prime":p,"module_dimension":D,"translated_rows":len(rows),
                              "rank":len(low),"separated":len(witnesses),
                              "not_separated":len(survivor_keys),
                              "survivor_keys":survivor_keys})
    # A candidate is excluded if any prime gives a non-membership witness.
    excluded=set()
    for p in PRIMES:
        excluded.update((w["pattern_index"],w["candidate_index_in_stage582"])
                        for w in all_witnesses[str(p)])
    survivors=sorted(set(candidates)-excluded)
    cert={
      "stage":"583-BE",
      "status":"complete_second_nonabelian_S5_quotient_Fox_module_test",
      "quotient":"S5",
      "quotient_order":120,
      "generator_images_as_permutations":GENERATOR_IMAGES,
      "source_representation_assignment_index":15152,
      "distinct_from_stage_583bd_representation":True,
      "relator_images_are_identity":relator_images==[0,0,0],
      "generated_subgroup_order":len(generated),
      "fox_convention":"Left Fox derivatives, d(uv)=d(u)+rho(u)d(v); normal-closure membership implies span of all left translates of relator derivative vectors.",
      "primes":PRIMES,
      "prime_results":prime_results,
      "summary":{"candidate_maps":len(candidates),
                 "separated_by_nonabelian_Fox_module":len(excluded),
                 "not_separated_by_tested_modules":len(survivors)},
      "survivors_by_sign_pattern":[{"pattern_index":k,"indices":[i for j,i in survivors if j==k]} for k in range(3)],
      "separation_witnesses_by_prime":all_witnesses,
      "independent_elimination":{"sparse_forward_and_reverse_pivot_orders_agree":True,
                                 "independent_dense_row_elimination_agrees":True},
      "fox_identity_validation":{"checks":fox_identity_checks,
                                 "all_candidate_images_lie_in_kernel_of_quotient":True,
                                 "fundamental_identity_verified_in_Fp_S5":True},
      "limitations":[
        "This tests one explicit surjective quotient G -> S5 and coefficients in the listed finite fields.",
        "A failed span test is a rigorous obstruction to membership in the full normal closure.",
        "Passing these finite-dimensional module tests does not prove normal-closure membership.",
        "The result concerns only the 612 candidates from Stage 583-F and does not establish peripheral realization."
      ]
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(cert,indent=2)+"\n")
    print(json.dumps(cert["summary"],indent=2))
    for x in prime_results: print(json.dumps(x))
if __name__=="__main__": main()
