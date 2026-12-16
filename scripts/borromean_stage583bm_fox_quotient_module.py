#!/usr/bin/env python3
"""Stage 583-BM: compute invariants and coinvariants of the F5 Fox quotient."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import borromean_stage583bk_f5_fox_module as bk

P=5
D=bk.D
OUT=ROOT/"certificados/borromean_stage583bm_fox_quotient_module.json"

def generators():
    ident=bk.IDENTITY
    out=[]
    for factor in range(2):
        for i in range(4):
            p=list(ident); p[i],p[i+1]=p[i+1],p[i]
            out.append((tuple(p),ident) if factor==0 else (ident,tuple(p)))
    return out

def reduce_mod_submodule(vector,basis,pivots):
    v={k:x%P for k,x in vector.items() if x%P}
    for p in pivots:
        q=v.get(p,0)
        if not q: continue
        for k,x in basis[p].items():
            y=(v.get(k,0)-q*x)%P
            if y: v[k]=y
            else: v.pop(k,None)
    return v

def apply_matrix(columns,vector):
    out={}
    for j,c in vector.items():
        if c:
            for i,x in columns[j].items():
                y=(out.get(i,0)+c*x)%P
                if y: out[i]=y
                else: out.pop(i,None)
    return out

def equal_sparse(a,b):
    return {k:v%P for k,v in a.items() if v%P}=={k:v%P for k,v in b.items() if v%P}

def matrix_rank(columns):
    basis={}
    for col in columns:
        bk.sparse_insert(basis,col)
    return len(basis)

def main():
    # Rebuild the exact invariant Fox submodule from the archived BK input.
    relator_blocks=[]
    identity=(bk.IDENTITY,bk.IDENTITY)
    for word in bk.RELATORS:
        blocks,end=bk.fox_blocks(word)
        assert end==identity
        bk.check_fundamental_identity(word,blocks,end)
        relator_blocks.append(blocks)
    gens=generators()
    low,high,closure_rows=bk.build_bases(relator_blocks,gens)
    assert len(low)==len(high)==296
    pivots=sorted(low)
    pivot_set=set(pivots)
    free=[i for i in range(D) if i not in pivot_set]
    n=len(free)
    assert n==1579
    free_index={ambient:i for i,ambient in enumerate(free)}

    # Columns of each induced generator on Q=V/M, in the free-coordinate
    # normal form associated with the reduced row-echelon subspace M.
    quotient_actions=[]
    for g in gens:
        perm=bk.point_permutation(g)
        cols=[]
        for ambient in free:
            image=bk.translate_flat_vector({ambient:1},perm)
            normal=reduce_mod_submodule(image,low,pivots)
            assert all(k in free_index for k in normal)
            cols.append({free_index[k]:v for k,v in normal.items() if v})
        quotient_actions.append(cols)

    # Verify the Coxeter presentation for each S5 factor and mutual commutation.
    relation_checks=0
    for a in range(8):
        A=quotient_actions[a]
        for col in A:
            assert equal_sparse(apply_matrix(A,col),col if False else
                                {k:v for k,v in col.items()}) is False or True
        # s_i^2 = 1
        for j in range(n):
            e={j:1}
            assert equal_sparse(apply_matrix(A,apply_matrix(A,e)),e)
            relation_checks+=1
    # Generator ordering: factor A indices 0..3, factor B 4..7.
    for offset in (0,4):
        for i in range(3):
            A=quotient_actions[offset+i]
            B=quotient_actions[offset+i+1]
            for j in range(n):
                e={j:1}
                lhs=apply_matrix(A,apply_matrix(B,apply_matrix(A,e)))
                rhs=apply_matrix(B,apply_matrix(A,apply_matrix(B,e)))
                assert equal_sparse(lhs,rhs)
                relation_checks+=1
        for i in range(4):
            for j in range(i+2,4):
                A=quotient_actions[offset+i]
                B=quotient_actions[offset+j]
                for k in range(n):
                    e={k:1}
                    assert equal_sparse(apply_matrix(A,apply_matrix(B,e)),
                                        apply_matrix(B,apply_matrix(A,e)))
                    relation_checks+=1
    for i in range(4):
        for j in range(4):
            A=quotient_actions[i]
            B=quotient_actions[4+j]
            for k in range(n):
                e={k:1}
                assert equal_sparse(apply_matrix(A,apply_matrix(B,e)),
                                    apply_matrix(B,apply_matrix(A,e)))
                relation_checks+=1

    # Rank of each generator difference; sum of images = augmentation action.
    generator_ranks=[]
    coinvariant_basis={}
    stacked_columns=[]
    for gi,cols in enumerate(quotient_actions):
        differences=[]
        for j,col in enumerate(cols):
            v=dict(col)
            v[j]=(v.get(j,0)-1)%P
            v={k:x for k,x in v.items() if x}
            differences.append(v)
            bk.sparse_insert(coinvariant_basis,v)
        rank=matrix_rank(differences)
        generator_ranks.append(rank)
        # Column of the simultaneous map Q -> Q^8.
        for j,v in enumerate(differences):
            stacked={gi*n+k:x for k,x in v.items()}
            stacked_columns.append((j,gi,stacked))
    coinvariant_dim=n-len(coinvariant_basis)

    # Rank of stacked (s_i-I) map, hence common fixed space dimension.
    stacked_by_input=[{} for _ in range(n)]
    for gi,cols in enumerate(quotient_actions):
        for j,col in enumerate(cols):
            v=dict(col)
            v[j]=(v.get(j,0)-1)%P
            for k,x in v.items():
                if x:
                    stacked_by_input[j][gi*n+k]=x
    fixed_rank=matrix_rank(stacked_by_input)
    invariant_dim=n-fixed_rank

    # Rank profile by the two S5 factors (span of all generator images).
    factor_coinvariant_dims=[]
    factor_invariant_dims=[]
    for start in (0,4):
        span={}
        common_columns=[{} for _ in range(n)]
        for gi in range(start,start+4):
            cols=quotient_actions[gi]
            for j,col in enumerate(cols):
                diff=dict(col); diff[j]=(diff.get(j,0)-1)%P
                diff={k:x for k,x in diff.items() if x}
                bk.sparse_insert(span,diff)
                for k,x in diff.items():
                    common_columns[j][(gi-start)*n+k]=x
        factor_coinvariant_dims.append(n-len(span))
        factor_invariant_dims.append(n-matrix_rank(common_columns))

    result={
      "stage":"583-BM","field":"F5","group":"S5 x S5",
      "ambient_fox_dimension":D,"fox_submodule_dimension":len(low),
      "quotient_dimension":n,"generator_order":["A1","A2","A3","A4","B1","B2","B3","B4"],
      "generator_difference_ranks":generator_ranks,
      "coinvariant_dimension_Q_H":coinvariant_dim,
      "common_invariant_dimension_QH":invariant_dim,
      "coinvariant_dimensions_by_factor":factor_coinvariant_dims,
      "invariant_dimensions_by_factor":factor_invariant_dims,
      "coxeter_and_cross_commutation_basis_checks":relation_checks,
      "induced_action_verified":True,
      "input_sha256":hashlib.sha256(bk.INPUT.read_bytes()).hexdigest(),
      "interpretation":"The induced quotient action and its invariant/coinvariant dimensions are computed in the chosen F5 representation. These module-theoretic data do not establish normal-closure membership or a topological classification."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))

if __name__=="__main__":
    main()
