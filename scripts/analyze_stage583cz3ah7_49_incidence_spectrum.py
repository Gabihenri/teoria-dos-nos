#!/usr/bin/env python3
"""AH.7.49: exact incidence rank certificates and numerical blocker spectra."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from pathlib import Path
import numpy as np

MANIFEST_SHA="c7e250ecbd08cb3ae2ee4b57ed90ebec10f652cec256b5e36942105724c1f595"
SOURCE_SHA="769d2f33bc4356293e5637c1029c2d4f3aed1cad711dc6646de03f97d486fadc"
ACTIVE=("P01","P04","P05","P09","P10","P11","P13","P17","P18","P20","P23","P24","P25")
PRIME=1000003

def load_manifest(path):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=MANIFEST_SHA: raise ValueError("manifest checksum mismatch")
    d=json.loads(raw)
    if d.get("source_sha256")!=SOURCE_SHA or d.get("active_classes")!=list(ACTIVE):
        raise ValueError("manifest provenance or active partition mismatch")
    return d

def normalize(edges, universe=ACTIVE):
    U=set(universe); out=set()
    for edge in edges:
        e=frozenset(edge)
        if not e or not e<=U: raise ValueError("empty edge or label outside universe")
        out.add(e)
    if not out: raise ValueError("empty hypergraph")
    return tuple(sorted(out,key=lambda x:(len(x),tuple(sorted(x)))))

def blocker(edges, universe=ACTIVE):
    E=normalize(edges,universe); U=tuple(universe); hits=[]
    for k in range(1,len(U)+1):
        for c in itertools.combinations(U,k):
            C=frozenset(c)
            if all(C & e for e in E) and not any(frozenset(old)<C for old in hits):
                hits.append(C)
    return tuple(sorted(hits,key=lambda x:(len(x),tuple(sorted(x)))))

def rank_mod(matrix, prime=PRIME):
    a=[[int(v)%prime for v in row] for row in matrix]
    if not a: return 0
    n,m=len(a),len(a[0]); pivot_row=0
    for col in range(m):
        pivot=next((r for r in range(pivot_row,n) if a[r][col]),None)
        if pivot is None: continue
        a[pivot_row],a[pivot]=a[pivot],a[pivot_row]
        inv=pow(a[pivot_row][col],prime-2,prime)
        a[pivot_row]=[(v*inv)%prime for v in a[pivot_row]]
        for r in range(n):
            if r==pivot_row or not a[r][col]: continue
            factor=a[r][col]
            a[r]=[(x-factor*y)%prime for x,y in zip(a[r],a[pivot_row])]
        pivot_row+=1
        if pivot_row==n: break
    return pivot_row

def analyze_family(edges, universe=ACTIVE):
    B=blocker(edges,universe)
    M=np.array([[int(v in b) for b in B] for v in universe],dtype=np.int64)
    row_sums=M.sum(axis=1)
    exact_lower=rank_mod(M.tolist())
    nonzero_rows=int(np.count_nonzero(row_sums))
    if exact_lower!=nonzero_rows:
        raise AssertionError("modular rank does not meet the zero-row upper bound")
    # Rank over F_p is a lower bound for rank over Q; zero rows give an upper bound.
    # Equality therefore certifies the rational rank exactly.
    gram=M@M.T
    eigen=np.linalg.eigvalsh(gram.astype(float))[::-1]
    eigen=np.where(eigen<1e-10,0.0,eigen)
    singular=np.sqrt(np.maximum(eigen,0.0))
    norms=np.sqrt(np.maximum(np.diag(gram),0))
    cosine=np.zeros_like(gram,dtype=float)
    for i in range(len(universe)):
        for j in range(len(universe)):
            if norms[i] and norms[j]: cosine[i,j]=gram[i,j]/(norms[i]*norms[j])
    pairs=[]
    for i,j in itertools.combinations(range(len(universe)),2):
        if norms[i] and norms[j]:
            pairs.append({"pair":universe[i]+"-"+universe[j],
              "cooccurrence":int(gram[i,j]),"cosine":float(cosine[i,j])})
    pairs.sort(key=lambda x:(-x["cosine"],x["pair"]))
    return {
      "blocker_count":len(B),"matrix_shape":[len(universe),len(B)],
      "row_sums":{v:int(row_sums[i]) for i,v in enumerate(universe)},
      "zero_support_classes":[v for i,v in enumerate(universe) if row_sums[i]==0],
      "gram_matrix":gram.tolist(),"singular_values":[round(float(x),9) for x in singular],
      "rational_rank":exact_lower,"nullity_in_class_space":len(universe)-exact_lower,
      "rank_certificate":{"field":"F_1000003","modular_rank_lower_bound":exact_lower,
        "nonzero_row_upper_bound":nonzero_rows,"bounds_match":True},
      "top_normalized_class_correlations":pairs[:10],
      "spectral_condition_nonzero":float(singular[0]/singular[exact_lower-1]) if exact_lower else None
    }

def analyze(manifest):
    out={}
    for threshold in ("0.01","0.1"):
        left=manifest["thresholds"]["{1,4}"][threshold]
        right=manifest["thresholds"]["{2,3}"][threshold]
        union=sorted({tuple(x) for x in left+right})
        out[threshold]={
          "{1,4}":analyze_family(left),
          "{2,3}":analyze_family(right),
          "union":analyze_family(union)
        }
    return {"status":"validated","stage":"AH.7.49","source_sha256":SOURCE_SHA,
      "manifest_sha256":MANIFEST_SHA,"active_classes":list(ACTIVE),
      "rank_method":"Exact rational rank is certified by a modular lower bound over F_1000003 matching the upper bound given by the number of nonzero rows.",
      "results_by_threshold":out,
      "interpretation_limit":"Singular values and normalized correlations describe finite incidence matrices of labelled blockers; they are not topological invariants, causal relations, or evidence of an underlying physical operator."}

def main():
    p=argparse.ArgumentParser();p.add_argument("--manifest",type=Path,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    result=analyze(load_manifest(a.manifest));a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\\n")
    print(json.dumps({t:{h:{"blockers":v["blocker_count"],"rank":v["rational_rank"],"nullity":v["nullity_in_class_space"],"singular_values":v["singular_values"],"zero_classes":v["zero_support_classes"]} for h,v in fam.items()} for t,fam in result["results_by_threshold"].items()},sort_keys=True))
if __name__=="__main__": main()
