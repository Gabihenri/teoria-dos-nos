#!/usr/bin/env python3
"""Stage 583-BH: modular Fox module in the faithful 25-point F2 representation of S5 x S5."""
import itertools,json,hashlib
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
INPUT=ROOT/"stage583bg_inputs.txt"
OUT=ROOT/"certificados/borromean_stage583bh_mod2_permutation_module.json"
RELATORS=[
 (2,-3,-2,3,1,-3,2,3,-2,-1),
 (3,-1,-3,1,2,-1,3,1,-3,-2),
 (1,-2,-1,2,3,-2,1,2,-1,-3),
]
BD=[(0,1,2,3,4),(0,1,2,4,3),(1,2,3,0,4)]
BE=[(0,1,2,4,3),(0,2,1,3,4),(1,2,3,0,4)]
N=5
Q=25
D=3*Q*Q

def compose(p,q):
    return tuple(p[q[i]] for i in range(5))
def inverse(p):
    out=[0]*5
    for i,x in enumerate(p):out[x]=i
    return tuple(out)
def pair_comp(a,b):
    return compose(a[0],b[0]),compose(a[1],b[1])
def pair_inv(a):
    return inverse(a[0]),inverse(a[1])
def pair_action(g):
    return tuple(5*g[0][a]+g[1][b] for a in range(5) for b in range(5))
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
    try:next(tokens);raise AssertionError("trailing candidate data")
    except StopIteration:pass
    assert len(out)==612
    assert sorted(k[0] for k in out)==[0]*204+[1]*204+[2]*204
    return out
def add_permutation_matrix(rows,g,sign=1):
    # P_g sends basis vector e_i to e_{g(i)}; over F2 signs coincide.
    action=pair_action(g)
    for i,dest in enumerate(action):
        rows[dest] ^= (1<<i)
def fox_matrices(word,images):
    mats=[[0]*Q for _ in range(3)]
    prefix=(tuple(range(5)),tuple(range(5)))
    for letter in word:
        j=abs(letter)-1
        if letter>0:
            add_permutation_matrix(mats[j],prefix)
            g=images[j]
        else:
            g=pair_inv(images[j])
            prefix=pair_comp(prefix,g)
            add_permutation_matrix(mats[j],prefix)
            continue
        prefix=pair_comp(prefix,g)
    return mats,prefix
def flatten_translate(mats,action):
    v=0
    for j in range(3):
        off=j*Q*Q
        for row,bits in enumerate(mats[j]):
            v |= bits << (off+action[row]*Q)
    return v
def insert_basis(basis,v):
    while v:
        low=v&-v;p=low.bit_length()-1
        old=basis.get(p)
        if old is None:
            basis[p]=v
            return True
        v^=old
    return False
def in_basis(basis,v):
    while v:
        low=v&-v;p=low.bit_length()-1
        old=basis.get(p)
        if old is None:return False,p
        v^=old
    return True,None
def insert_basis_high(basis,v):
    while v:
        p=v.bit_length()-1
        old=basis.get(p)
        if old is None:
            basis[p]=v
            return True
        v^=old
    return False
def in_basis_high(basis,v):
    while v:
        p=v.bit_length()-1
        old=basis.get(p)
        if old is None:return False,p
        v^=old
    return True,None
def right_multiply(bits,g):
    action=pair_action(g);out=0
    for i,src in enumerate(action):
        if (bits>>src)&1:out|=1<<i
    return out
def fox_identity(mats,endpoint):
    lhs=[0]*Q
    for j,g in enumerate(IMAGE_PAIRS):
        for r,bits in enumerate(mats[j]):
            lhs[r]^=right_multiply(bits,g)^bits
    rhs=[0]*Q
    act=pair_action(endpoint)
    for i,dest in enumerate(act):
        rhs[dest]^=1<<i
        rhs[i]^=1<<i
    assert lhs==rhs
def word_key(words):
    return [[int(x) for x in w] for w in words]

IMAGE_PAIRS=[(BD[i],BE[i]) for i in range(3)]
def main():
    candidates=read_candidates()
    # Verify relators vanish in the faithful product action.
    rel_checks=[]
    for i,w in enumerate(RELATORS):
        mats,end=fox_matrices(w,IMAGE_PAIRS)
        assert end==(tuple(range(5)),tuple(range(5)))
        fox_identity(mats,end);rel_checks.append(True)
    # Explicitly enumerate the product group and certify its order.
    perms=list(itertools.permutations(range(5)))
    assert len(set(perms))==120
    product_actions={pair_action((a,b)) for a in perms for b in perms}
    assert len(product_actions)==14400
    # All three coordinates are the same S5 x S5 product representation.
    for key,words in candidates.items():
        for w in words:
            end=eval_word(w,IMAGE_PAIRS)
            assert end==(tuple(range(5)),tuple(range(5))),(key,w,end)
    # Generate the left module from all translates of the three relator
    # derivative triples.  Each triple is a 3x25x25 binary tensor.
    relator_matrices=[fox_matrices(rel,IMAGE_PAIRS)[0] for rel in RELATORS]
    basis={}
    orbit_rows=0
    for a in perms:
        for b in perms:
            action=pair_action((a,b))
            for mats in relator_matrices:
                insert_basis(basis,flatten_translate(mats,action))
                orbit_rows+=1
    rank=len(basis)
    separated={}
    membership_checks=0
    for key,words in sorted(candidates.items()):
        failed=None
        for wi,w in enumerate(words,1):
            mats,end=fox_matrices(w,IMAGE_PAIRS)
            fox_identity(mats,end)
            ok,pivot=in_basis(basis,flatten_translate(mats,tuple(range(Q))))
            membership_checks+=1
            if not ok:
                failed={"pattern":key[0],"candidate_index":key[1],"word_index":wi,"missing_pivot":pivot}
                break
        if failed:separated[f"{key[0]}:{key[1]}"]=failed
    # Independent high-pivot elimination over the same exact orbit rows.
    basis_high={}
    for a in perms:
        for b in perms:
            action=pair_action((a,b))
            for mats in relator_matrices:
                insert_basis_high(basis_high,flatten_translate(mats,action))
    assert len(basis_high)==rank
    independent_checks=0
    for key,words in sorted(candidates.items()):
        for w in words:
            mats,_=fox_matrices(w,IMAGE_PAIRS)
            ok,_=in_basis_high(basis_high,flatten_translate(mats,tuple(range(Q))))
            primary,_=in_basis(basis,flatten_translate(mats,tuple(range(Q))))
            assert ok==primary,(key,w,ok,primary)
            independent_checks+=1
    assert independent_checks==1836
    # Positive controls: defining relators and conjugates must lie in the module.
    controls={}
    positive=RELATORS+[ (1,)+RELATORS[0]+(-1,) ]
    for i,w in enumerate(positive):
        mats,end=fox_matrices(w,IMAGE_PAIRS)
        ok,_=in_basis(basis,flatten_translate(mats,tuple(range(Q))))
        assert ok
        controls[f"positive_{i+1}"]=True
    # Negative control: a free generator has nonzero Fox class.
    mats,end=fox_matrices((1,),IMAGE_PAIRS)
    negative_ok,_=in_basis(basis,flatten_translate(mats,tuple(range(Q))))
    assert not negative_ok
    controls["negative_m1_rejected"]=True
    result={
      "stage":"583-BH","field":"F2","representation":"faithful permutation action of S5 x S5 on 25 ordered pairs",
      "group_order":len(product_actions),"module_dimension":D,"relator_orbit_rows":orbit_rows,
      "module_rank":rank,"independent_module_rank":len(basis_high),
      "independent_membership_checks":independent_checks,
      "candidate_count":len(candidates),"candidate_word_checks":membership_checks,
      "separated_candidate_count":len(separated),"separated_candidates":separated,
      "candidate_images_all_identity":True,"relator_images_all_identity":True,
      "fox_fundamental_identity_checks":len(RELATORS)+membership_checks,
      "positive_controls":controls,"negative_control_m1_in_module":negative_ok,
      "basis_pivots":sorted(basis),"input_sha256":hashlib.sha256(INPUT.read_bytes()).hexdigest()
    }
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({k:result[k] for k in ("group_order","module_dimension","relator_orbit_rows","module_rank","candidate_count","candidate_word_checks","separated_candidate_count","positive_controls","negative_control_m1_in_module")},sort_keys=True))
if __name__=="__main__":main()
