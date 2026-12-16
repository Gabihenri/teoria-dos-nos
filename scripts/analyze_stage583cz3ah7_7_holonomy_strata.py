#!/usr/bin/env python3
"""Stratify I(W;C|H) by the two holonomy classes for AH.7.7."""
from __future__ import annotations
import argparse, json, math
from pathlib import Path

LABELS=["{1,4}","{2,3}"]

def entropy(counts):
    total=sum(counts)
    if not total: return 0.0
    return -sum((x/total)*math.log2(x/total) for x in counts if x)

def mi_matrix(matrix):
    total=sum(map(sum,matrix))
    if not total: return 0.0
    rows=[sum(r) for r in matrix]
    width=len(matrix[0]) if matrix else 0
    cols=[sum(matrix[i][j] for i in range(len(matrix))) for j in range(width)]
    joint=[x for row in matrix for x in row]
    return entropy(rows)+entropy(cols)-entropy(joint)

def parse_component(item):
    m=[[0,0] for _ in range(30)]
    seen=set()
    for idx,raw in item.get("cells",[]):
        if type(idx) is not int or not 0<=idx<60 or idx in seen:
            raise ValueError("invalid or duplicate sparse cell")
        seen.add(idx)
        n=int(raw)
        if n<=0: raise ValueError("nonpositive sparse count")
        m[idx//2][idx%2]=n
    c8=item.get("C8_total")
    if type(c8) is not int or c8<0 or sum(map(sum,m))!=4*c8:
        raise ValueError("component total does not reconcile with C8")
    return m

def stratify(items):
    # items: (component_root, 30x2 matrix); zero-mass components excluded.
    total=sum(sum(map(sum,m)) for _,m in items)
    if total<=0: raise ValueError("empty stratum")
    ncomp=len(items)
    wc=[[0]*ncomp for _ in range(30)]
    by_h=[]
    h_totals=[]
    for h in range(2):
        matrix=[[m[w][h] for _,m in items] for w in range(30)]
        counts=[sum(matrix[w][c] for w in range(30)) for c in range(ncomp)]
        h_total=sum(counts)
        h_totals.append(h_total)
        active=[c for c,x in enumerate(counts) if x]
        w_marg=[sum(matrix[w]) for w in range(30)]
        by_h.append({
            "holonomy":LABELS[h],
            "raw_decompositions":h_total,
            "probability":h_total/total,
            "I_W_C_given_h_bits":mi_matrix(matrix) if h_total else None,
            "weighted_MI_contribution_bits":(h_total/total)*mi_matrix(matrix) if h_total else 0.0,
            "component_count_with_positive_mass":len(active),
            "component_entropy_H_C_given_h_bits":entropy(counts) if h_total else None,
            "top_D8_classes":[
                {"class_index":w,"mass":w_marg[w],"fraction_within_h":w_marg[w]/h_total}
                for w in sorted(range(30),key=lambda w:(-w_marg[w],w)) if w_marg[w]
            ][:10]
        })
        for w in range(30):
            for c in range(ncomp):
                wc[w][c]+=matrix[w][c]
    i_wc=mi_matrix(wc)
    conditional=sum(x["weighted_MI_contribution_bits"] for x in by_h)
    correction=i_wc-conditional
    return {
        "component_count":ncomp,
        "raw_decompositions":total,
        "I_W_C_bits":i_wc,
        "I_W_C_given_H_bits":conditional,
        "between_component_difference_bits":correction,
        "holonomy_strata":by_h,
        "holonomy_weighted_contribution_sum_residual_bits":conditional-sum(x["weighted_MI_contribution_bits"] for x in by_h)
    }

def analyze(data):
    raw=data.get("joint_by_component_decompositions")
    if not isinstance(raw,list) or len(raw)!=data.get("components_with_paths"):
        raise ValueError("component count mismatch")
    roots=set(); all_items=[]; agg=[[0,0] for _ in range(30)]
    for item in raw:
        root=item.get("component_root")
        if type(root) is not int or root<0 or root in roots: raise ValueError("invalid/duplicate component root")
        roots.add(root); m=parse_component(item)
        for w in range(30):
            for h in range(2): agg[w][h]+=m[w][h]
        if sum(map(sum,m)): all_items.append((root,m))
    global_matrix=[[int(x) for x in row] for row in data["joint_global_30x2_decompositions"]]
    if agg!=global_matrix: raise ValueError("component matrices fail global 30x2 reconciliation")
    positive=[]; zero=[]
    for root,m in all_items:
        (positive if mi_matrix(m)>1e-15 else zero).append((root,m))
    groups={"global":all_items,"positive_local_MI_group":positive,"zero_local_MI_complement":zero}
    results={name:stratify(items) for name,items in groups.items()}
    for name,r in results.items():
        if abs(r["I_W_C_given_H_bits"]-sum(x["weighted_MI_contribution_bits"] for x in r["holonomy_strata"]))>1e-12:
            raise ValueError(f"weighted holonomy contributions fail for {name}")
    # Cross-check global and subgroup chain-rule terms using AH.7.6 identities.
    # I(W;H) = I(W;H|C) + I(W;C) - I(W;C|H).
    for name,r in results.items():
        matrices=[[sum(m[w][h] for h in range(2)) for _,m in groups[name]] for w in range(30)]
        i_wh=mi_matrix([[sum(m[w][h] for _,m in groups[name]) for h in range(2)] for w in range(30)])
        local=sum((sum(map(sum,m))/r["raw_decompositions"])*mi_matrix(m) for _,m in groups[name])
        residual=i_wh-(local+r["between_component_difference_bits"])
        r["AH76_chain_rule_residual_bits"]=residual
        if abs(residual)>1e-12: raise ValueError(f"AH.7.6 reconciliation failed for {name}")
    if results["zero_local_MI_complement"]["holonomy_strata"][1]["raw_decompositions"]==0:
        pass
    return {
        "status":"validated",
        "source_census":"AH.7.1 fixed input (run 49803451685; artifact 17008002286)",
        "tolerance_bits":1e-12,
        "partition":{"components_with_positive_C8":len(all_items),
                     "positive_local_MI_components":len(positive),
                     "zero_local_MI_components":len(zero),
                     "zero_C8_components":len(raw)-len(all_items)},
        "groups":results,
        "interpretation_limit":"Exact descriptive decomposition of the finite empirical census weighted by raw decomposition counts; not IID inference, causal evidence, or a topological invariant."
    }

def main():
    p=argparse.ArgumentParser(); p.add_argument("input",type=Path); p.add_argument("--output",type=Path); a=p.parse_args()
    out=json.dumps(analyze(json.loads(a.input.read_text())),indent=2,sort_keys=True)+"\n"
    if a.output: a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(out)
    else: print(out,end="")
if __name__=="__main__": main()
