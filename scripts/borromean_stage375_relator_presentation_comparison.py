#!/usr/bin/env python3
"""Stage 375: compare closed-braid and marked Wirtinger relators."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
A=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
B=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
OUT=ROOT/"certificados/borromean_stage375_relator_presentation_comparison.json"

def reduce(w):
    out=[]
    for g,e in w:
        if out and out[-1][0]==g and out[-1][1]==-e: out.pop()
        else: out.append((g,e))
    return out

def inv(w): return [(g,-e) for g,e in reversed(w)]
def rotate(w,k): return w[k:]+w[:k]
def cyclic_class(w):
    w=reduce(w)
    if not w: return ()
    variants=[]
    for v in (w,inv(w)):
        variants += [tuple(rotate(v,k)) for k in range(len(v))]
    return min(variants)

def encode(w): return [[g,e] for g,e in w]

def main():
    a=json.loads(A.read_text())
    b=json.loads(B.read_text())
    target={k:[(g,e) for g,e in v] for k,v in a["target_presentation"]["relators"].items()}
    cand={k:[(g.replace("x","m"),e) for g,e in v] for k,v in b["borromean_filling"]["closure_relators"].items()}
    matches={}
    for ck,cw in cand.items():
        matches[ck]=[]
        for tk,tw in target.items():
            if cyclic_class(cw)==cyclic_class(tw):
                matches[ck].append(tk)
    # Also compare all cyclically reduced lengths and exponent sums.
    lengths={k:len(reduce(v)) for k,v in cand.items()}
    target_lengths={k:len(reduce(v)) for k,v in target.items()}
    # A relator-level exact match is stronger than a mere group-isomorphism claim.
    exact=all(matches.values())
    result={
      "stage":375,
      "status":"direct_marked_relator_match" if exact else "direct_marked_relator_match_not_found",
      "identification_tested":"candidate x_i mapped directly to Stage 329 Wirtinger meridians m_i",
      "candidate_relator_cyclic_matches":matches,
      "candidate_cyclically_reduced_lengths":lengths,
      "wirtinger_cyclically_reduced_lengths":target_lengths,
      "direct_relator_system_match":exact,
      "interpretation":"A match means each candidate closure relator is conjugate in the free group to one of the displayed Wirtinger relators or its inverse. Failure of this narrow test does not rule out equality of normal closures, a different Nielsen marking, or a general isomorphism.",
      "limitations":[
        "Cyclic-conjugacy matching is only a sufficient test for relator correspondence, not a decision procedure for equality of normal closures.",
        "No general Nielsen equivalence search is claimed.",
        "No peripheral longitude comparison is made by this test."
      ],
      "verifier":"scripts/borromean_stage375_relator_presentation_comparison.py"
    }
    OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print("Candidate-to-Wirtinger direct relator matches:",matches)
    print("Direct relator-system match:",exact)

if __name__=="__main__": main()
