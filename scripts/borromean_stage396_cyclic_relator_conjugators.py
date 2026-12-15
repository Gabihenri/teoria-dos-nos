#!/usr/bin/env python3
"""Stage 396: exact free-group conjugacy witnesses for cyclic relator transport."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
W=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
C=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
PREV=ROOT/"certificados/borromean_stage395_c3_discrepancy_transport.json"
OUT=ROOT/"certificados/borromean_stage396_cyclic_relator_conjugators.json"

def inv(a): return -a
def reduce(w):
    s=[]
    for a in w:
        if s and s[-1]==-a: s.pop()
        else: s.append(a)
    return tuple(s)
def cyclic_reduce(w):
    w=list(reduce(w)); c=[]
    while len(w)>1 and w[0]==-w[-1]:
        a=w.pop(0); w.pop()
        c.append(a)
    return tuple(w),tuple(c)
def rotate_conjugacy(u,v):
    if len(u)!=len(v): return None
    for k in range(len(u)):
        p=u[:k]
        rot=u[k:]+u[:k]
        if rot==v: return p
    return None
def conjugacy_witness(U,V):
    """Return q with V=q^-1 U q, or None; words are freely reduced."""
    U=reduce(U); V=reduce(V)
    cu,au=cyclic_reduce(U); cv,av=cyclic_reduce(V)
    p=rotate_conjugacy(cu,cv)
    if p is None: return None
    # U = au cu au^-1; V = av cv av^-1; cv=p^-1 cu p.
    # Hence V=(au p av^-1)^-1 U (au p av^-1).
    q=reduce(au+p+tuple(-x for x in reversed(av)))
    if reduce(tuple(-x for x in reversed(q))+U+q)!=V:
        raise AssertionError("conjugator reconstruction failed")
    return q
def encode(w):
    names={1:"m1",-1:"m1^-1",2:"m2",-2:"m2^-1",3:"m3",-3:"m3^-1"}
    return " ".join(names[x] for x in w) if w else "1"
def parse(seq, prefix="m"):
    ix={"m1":1,"m2":2,"m3":3,"x1":1,"x2":2,"x3":3}
    return reduce(tuple(ix[g]*e for g,e in seq))
def sigma(w): return tuple((1 if x>0 else -1)*((abs(x)%3)+1) for x in w)
def invword(w): return tuple(-x for x in reversed(w))
def test_family(label, rels):
    out={}
    for i,j in ((1,2),(2,3),(3,1)):
        S=sigma(rels[i]); T=rels[j]
        q=conjugacy_witness(S,T)
        qi=conjugacy_witness(S,invword(T))
        out[f"{i}_to_{j}"]={
          "sigma_source":encode(S),"target":encode(T),
          "conjugate_to_target":q is not None,
          "target_conjugator_q_where_target_qinv_sigma_q":encode(q) if q is not None else None,
          "conjugate_to_target_inverse":qi is not None,
          "inverse_conjugator_q_where_target_inverse_qinv_sigma_q":encode(qi) if qi is not None else None,
          "sigma_cubed_exactly_identity":sigma(sigma(sigma(rels[i])))==rels[i]
        }
    return out
def main():
    assert json.loads(PREV.read_text())["stage"]==395
    w=json.loads(W.read_text()); c=json.loads(C.read_text())
    wr={i:parse(w["target_presentation"]["relators"][f"R{i}"]) for i in (1,2,3)}
    cr={i:parse(c["borromean_filling"]["closure_relators"][f"r{i}"]) for i in (1,2,3)}
    result={
      "stage":396,
      "method":"exact free reduction and cyclic reduction in F3; conjugacy witnesses verified by direct substitution",
      "action":"sigma(m1)=m2, sigma(m2)=m3, sigma(m3)=m1",
      "Wirtinger_relators":test_family("R",wr),
      "candidate_closure_relators":test_family("r",cr),
      "limitations":"These are free-group conjugacy tests for the listed relators under the literal generator permutation. They do not determine equality of normal closures, automorphism conjugacy, the induced action on two-sided ideals, or equivalence of peripheral systems."
    }
    OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,indent=2))
if __name__=="__main__": main()
\n# Trigger Stage 396 workflow on the synchronized main head.\n