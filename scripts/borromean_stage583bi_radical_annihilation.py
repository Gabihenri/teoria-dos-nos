#!/usr/bin/env python3
"""Stage 583-BI: split the 25-point permutation module and certify radical annihilation."""
import itertools,json,hashlib
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
INPUT=ROOT/"stage583bg_inputs.txt"
OUT=ROOT/"certificados/borromean_stage583bi_radical_annihilation.json"
RELATORS=[
 (2,-3,-2,3,1,-3,2,3,-2,-1),
 (3,-1,-3,1,2,-1,3,1,-3,-2),
 (1,-2,-1,2,3,-2,1,2,-1,-3),
]
BD=[(0,1,2,3,4),(0,1,2,4,3),(1,2,3,0,4)]
BE=[(0,1,2,4,3),(0,2,1,3,4),(1,2,3,0,4)]
IMAGE_PAIRS=[(BD[i],BE[i]) for i in range(3)]
BLOCK_DIMS=(1,4,4,16)
D=sum(3*d*d for d in BLOCK_DIMS)

def compose(p,q): return tuple(p[q[i]] for i in range(5))
def inverse(p):
    out=[0]*5
    for i,x in enumerate(p):out[x]=i
    return tuple(out)
def pair_comp(a,b):return compose(a[0],b[0]),compose(a[1],b[1])
def pair_inv(a):return inverse(a[0]),inverse(a[1])
def eval_word(word,images):
    x=(tuple(range(5)),tuple(range(5)))
    for letter in word:
        g=images[abs(letter)-1]
        x=pair_comp(x,g if letter>0 else pair_inv(g))
    return x
def read_candidates():
    tokens=iter(INPUT.read_text().split());n=int(next(tokens));out={}
    for _ in range(n):
        key=(int(next(tokens)),int(next(tokens)));words=[]
        for _ in range(3):
            k=int(next(tokens));words.append(tuple(int(next(tokens)) for _ in range(k)))
        assert key not in out;out[key]=words
    try:next(tokens);raise AssertionError("trailing input")
    except StopIteration:pass
    assert len(out)==612
    assert sorted(k[0] for k in out)==[0]*204+[1]*204+[2]*204
    return out
def u_matrix(p):
    # U = {x in F2^5 : sum x_i=0}, basis e_0+e_4,...,e_3+e_4.
    rows=[0]*4
    for col in range(4):
        for dest in (p[col],p[4]):
            if dest<4:rows[dest]^=1<<col
    return tuple(rows)
def kron(A,B):
    a=len(A);b=len(B);out=[0]*(a*b)
    for i in range(a):
        for j in range(b):
            bits=0
            for k in range(a):
                if (A[i]>>k)&1:
                    for l in range(b):
                        if (B[j]>>l)&1:bits^=1<<(k*b+l)
            out[i*b+j]=bits
    return tuple(out)
def rep_blocks(g):
    A=u_matrix(g[0]);B=u_matrix(g[1])
    I4=(1,2,4,8)
    return ((1,),B,A,kron(A,B))
def mat_add(A,B):return tuple(x^y for x,y in zip(A,B))
def left_mul(A,M):
    d=len(A);out=[0]*d
    for i,bits in enumerate(A):
        row=0
        while bits:
            low=bits&-bits;k=low.bit_length()-1;row^=M[k];bits^=low
        out[i]=row
    return tuple(out)
def fox_blocks(word,images):
    mats=[[ [0]*d for _ in range(d)] for d in BLOCK_DIMS for _ in range(3)]
    # store [generator][block][row]
    mats=[[[0]*d for d in BLOCK_DIMS] for _ in range(3)]
    prefix=(tuple(range(5)),tuple(range(5)))
    for letter in word:
        j=abs(letter)-1
        if letter<0:prefix=pair_comp(prefix,pair_inv(images[j]))
        reps=rep_blocks(prefix)
        for bi,R in enumerate(reps):
            mats[j][bi]=[x^y for x,y in zip(mats[j][bi],R)]
        if letter>0:prefix=pair_comp(prefix,images[j])
    return mats,prefix
def flatten(mats):
    v=0;off=0
    for j in range(3):
        for bi,d in enumerate(BLOCK_DIMS):
            for row,bits in enumerate(mats[j][bi]):
                v |= bits << (off+row*d)
            off+=d*d
    assert off*3//3==D
    return v
def translate(mats,g):
    reps=rep_blocks(g)
    out=[]
    for j in range(3):
        for bi,R in enumerate(reps):out.append(left_mul(R,mats[j][bi]))
    # convert flat list of matrices to same layout
    v=0;off=0
    for j in range(3):
        for bi,d in enumerate(BLOCK_DIMS):
            M=out[j*4+bi]
            for row,bits in enumerate(M):v|=bits<<(off+row*d)
            off+=d*d
    return v
def insert(basis,v,high=False):
    while v:
        p=v.bit_length()-1 if high else (v&-v).bit_length()-1
        old=basis.get(p)
        if old is None:basis[p]=v;return True
        v^=old
    return False
def member(basis,v,high=False):
    while v:
        p=v.bit_length()-1 if high else (v&-v).bit_length()-1
        old=basis.get(p)
        if old is None:return False,p
        v^=old
    return True,None
def span_rank(vectors):
    b={}
    for v in vectors:insert(b,v)
    return len(b)
def main():
    candidates=read_candidates()
    perms=list(itertools.permutations(range(5)))
    assert len(perms)==120
    # Verify relators and all candidate words map to identity in H.
    for w in RELATORS:assert eval_word(w,IMAGE_PAIRS)==(tuple(range(5)),tuple(range(5)))
    for key,words in candidates.items():
        for w in words:assert eval_word(w,IMAGE_PAIRS)==(tuple(range(5)),tuple(range(5))),(key,w)
    # The augmentation module U is irreducible: its 120 S5 matrices span M4(F2).
    U_mats=[u_matrix(p) for p in perms]
    U_rank=span_rank([sum(row<<(4*i) for i,row in enumerate(M)) for M in U_mats])
    assert U_rank==16
    # Tensor product U tensor U has full M16(F2) image (dimension 256).
    tensor_mats=[kron(A,B) for A in U_mats for B in U_mats]
    tensor_rank=span_rank([sum(row<<(16*i) for i,row in enumerate(M)) for M in tensor_mats])
    assert tensor_rank==256
    # F2^5 = 1 direct-sum U since 5 is odd. Thus V=F2^5 tensor F2^5
    # splits as 1, U(second), U(first), U(first) tensor U(second).
    # Each summand is simple; hence the Jacobson radical of F2[H]
    # annihilates this entire 25-dimensional module.
    rel_mats=[fox_blocks(w,IMAGE_PAIRS)[0] for w in RELATORS]
    basis={};orbit_rows=0
    for a in perms:
        for b in perms:
            g=(a,b)
            for mats in rel_mats:
                insert(basis,translate(mats,g));orbit_rows+=1
    rank=len(basis)
    high={}
    for a in perms:
        for b in perms:
            for mats in rel_mats:insert(high,translate(mats,(a,b)),True)
    assert len(high)==rank
    separated={};checks=0
    for key,words in sorted(candidates.items()):
        failed=None
        for wi,w in enumerate(words,1):
            mats,end=fox_blocks(w,IMAGE_PAIRS)
            assert end==(tuple(range(5)),tuple(range(5)))
            v=flatten(mats)
            ok,p=member(basis,v)
            ok2,_=member(high,v,True)
            assert ok==ok2,(key,wi,ok,ok2)
            checks+=1
            if not ok:
                failed={"pattern":key[0],"candidate_index":key[1],"word_index":wi,"missing_pivot":p}
                break
        if failed:separated[f"{key[0]}:{key[1]}"]=failed
    # Check rank and membership agree with the prior unsplit 25-point certificate.
    prior=json.loads((ROOT/"certificados/borromean_stage583bh_mod2_permutation_module.json").read_text())
    assert prior["module_rank"]==rank==296
    assert prior["candidate_word_checks"]==1836
    # Controls
    positive=RELATORS+[(1,)+RELATORS[0]+(-1,)]
    for w in positive:assert member(basis,flatten(fox_blocks(w,IMAGE_PAIRS)[0]))[0]
    assert not member(basis,flatten(fox_blocks((1,),IMAGE_PAIRS)[0]))[0]
    result={
      "stage":"583-BI","field":"F2","group_order":14400,
      "module_decomposition_dimensions":[1,4,4,16],
      "ambient_block_diagonal_dimension":D,
      "augmentation_S5_matrix_algebra_rank":U_rank,
      "tensor_UU_matrix_algebra_rank":tensor_rank,
      "jacobson_radical_action":"zero on each simple summand; hence zero on the 25-point module",
      "orbit_rows":orbit_rows,"module_rank":rank,"independent_high_pivot_rank":len(high),
      "candidate_count":len(candidates),"candidate_word_checks":checks,
      "separated_candidate_count":len(separated),"separated_candidates":separated,
      "matches_stage_583bh_rank":True,"positive_controls":4,"negative_control_m1_rejected":True,
      "input_sha256":hashlib.sha256(INPUT.read_bytes()).hexdigest()
    }
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({k:result[k] for k in ("module_decomposition_dimensions","ambient_block_diagonal_dimension","augmentation_S5_matrix_algebra_rank","tensor_UU_matrix_algebra_rank","orbit_rows","module_rank","candidate_count","candidate_word_checks","separated_candidate_count")},sort_keys=True))
if __name__=="__main__":main()
