#!/usr/bin/env python3
"""AH.7.359: characterize planar gluing of two cyclic n-dart patches."""
from itertools import permutations


def permutation_cycles(p):
    unseen=set(range(len(p))); count=0
    while unseen:
        start=min(unseen); cur=start
        while cur in unseen:
            unseen.remove(cur); cur=p[cur]
        if cur!=start: raise ValueError("not a permutation")
        count+=1
    return count


def inverse(p):
    q=[None]*len(p)
    for i,j in enumerate(p):
        if not isinstance(j,int) or j<0 or j>=len(p) or q[j] is not None:
            raise ValueError("matching must be a permutation")
        q[j]=i
    return q


def face_count_from_matching(p):
    """For two n-valent vertices, count cycles of phi=sigma alpha."""
    n=len(p)
    if n<2: raise ValueError("n must be at least 2")
    pinv=inverse(p)
    # Two applications of phi, restricted to left darts:
    # T(i)=pi^{-1}(pi(i)+1)+1 (mod n).
    T=[(pinv[(p[i]+1)%n]+1)%n for i in range(n)]
    # Each phi-face alternates left/right and corresponds to one T-cycle.
    return permutation_cycles(T), T


def genus_from_matching(p):
    n=len(p)
    F,T=face_count_from_matching(p)
    # V=2, E=n, C=1; chi=V-E+F=2-n+F.
    numerator=n-F
    if numerator<0 or numerator%2:
        raise ValueError("invalid orientable genus parity")
    return numerator//2, F, T


def is_anticyclic(p):
    n=len(p)
    return any(tuple((k-i)%n for i in range(n))==tuple(p) for k in range(n))


def classify(n):
    rows=[]
    for p in permutations(range(n)):
        g,F,T=genus_from_matching(p)
        rows.append({"matching":list(p),"faces":F,"genus":g,
                     "anticyclic":is_anticyclic(p)})
    planar=[r for r in rows if r["genus"]==0]
    assert all(r["anticyclic"] for r in planar)
    assert all(r["genus"]==0 for r in rows if r["anticyclic"])
    return {"n":n,"total":len(rows),"planar_count":len(planar),
            "genus_distribution":{g:sum(r["genus"]==g for r in rows)
                                  for g in sorted({r["genus"] for r in rows})},
            "planar_matchings":[r["matching"] for r in planar]}


def verify():
    results=[classify(n) for n in range(2,8)]
    expected={2:2,3:3,4:4,5:5,6:6,7:7}
    assert {r["n"]:r["planar_count"] for r in results}==expected
    # The criterion is structural and valid for every n>=2:
    # genus zero iff F=n iff T is identity iff pi(i)=k-i mod n.
    p=[(3-i)%4 for i in range(4)]
    assert genus_from_matching(p)[0]==0 and is_anticyclic(p)
    return {"enumerated_sizes":{r["n"]:r["total"] for r in results},
            "planar_counts":{r["n"]:r["planar_count"] for r in results},
            "criterion":"For two cyclic n-dart patches joined by a bijection pi, genus zero iff pi(i)=k-i (mod n) for some k.",
            "proof_kernel":"F equals the number of cycles of T(i)=pi^{-1}(pi(i)+1)+1. F<=n, with equality iff T is identity; this is equivalent to pi(i-1)=pi(i)+1, hence pi(i)=k-i mod n.",
            "scope":"Two vertices with one n-cycle rotation each and all n darts paired across the patches; no arbitrary multi-vertex patches."}


if __name__=="__main__":
    print(verify())
