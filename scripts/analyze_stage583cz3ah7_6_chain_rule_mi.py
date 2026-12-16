#!/usr/bin/env python3
"""Chain-rule decomposition of W-D8 / H-holonomy MI by component."""
from __future__ import annotations
import argparse, json, math
from pathlib import Path

def entropy(counts):
    total=sum(counts)
    if not total: return 0.0
    return -sum((x/total)*math.log2(x/total) for x in counts if x)

def mi_matrix(m):
    total=sum(map(sum,m))
    if not total: return 0.0
    rows=[sum(r) for r in m]
    width=len(m[0]) if m else 0
    cols=[sum(m[w][j] for w in range(len(m))) for j in range(width)]
    joint=[x for row in m for x in row]
    return entropy(rows)+entropy(cols)-entropy(joint)

def component_matrix(item):
    m=[[0,0] for _ in range(30)]
    seen=set()
    for idx,raw in item.get("cells",[]):
        if type(idx) is not int or not 0<=idx<60 or idx in seen:
            raise ValueError("invalid or duplicate sparse cell")
        seen.add(idx); value=int(raw)
        if value<=0: raise ValueError("nonpositive sparse count")
        m[idx//2][idx%2]=value
    c8=item.get("C8_total")
    if type(c8) is not int or c8<0 or sum(map(sum,m))!=4*c8:
        raise ValueError("component total does not reconcile with C8")
    return m

def metrics(items):
    # Counts indexed [component][D8 class][holonomy class].
    total=sum(sum(map(sum,m)) for _,m in items)
    if total<=0: raise ValueError("empty group")
    wc=[sum(map(sum,m)) for _,m in items]
    w_marg=[0]*30; h_marg=[0]*2
    wh=[[0,0] for _ in range(30)]
    w_c=[[0]*len(items) for _ in range(30)]
    h_c=[[0]*len(items) for _ in range(2)]
    c_h=[[[0,0] for _ in range(30)] for _ in items]
    local_weighted=0.0
    for ci,(_,m) in enumerate(items):
        n=wc[ci]
        if not n: continue
        local_weighted += (n/total)*mi_matrix(m)
        for w in range(30):
            row=sum(m[w])
            w_c[w][ci]=row
            for h in range(2):
                x=m[w][h]
                wh[w][h]+=x; w_marg[w]+=x; h_marg[h]+=x
                h_c[h][ci]+=x
                c_h[ci][w][h]=x
    # I(W;H), I(W;H|C), I(W;C), I(W;C|H)
    i_wh=mi_matrix(wh)
    i_wh_given_c=local_weighted
    i_wc=mi_matrix(w_c)
    i_wc_given_h=0.0
    for h in range(2):
        h_total=h_marg[h]
        if not h_total: continue
        sub=[[c_h[ci][w][h] for ci in range(len(items))] for w in range(30)]
        i_wc_given_h += (h_total/total)*mi_matrix(sub)
    rhs=i_wh_given_c+i_wc-i_wc_given_h
    return {
        "component_count":len(items),
        "raw_decompositions":total,
        "I_W_H_bits":i_wh,
        "I_W_H_given_C_bits":i_wh_given_c,
        "I_W_C_bits":i_wc,
        "I_W_C_given_H_bits":i_wc_given_h,
        "between_component_difference_bits":i_wc-i_wc_given_h,
        "chain_rule_rhs_bits":rhs,
        "chain_rule_residual_bits":i_wh-rhs
    }

def analyze(data):
    components=data.get("joint_by_component_decompositions")
    if not isinstance(components,list) or len(components)!=data.get("components_with_paths"):
        raise ValueError("component count mismatch")
    roots=set(); parsed=[]; aggregate=[[0,0] for _ in range(30)]
    for item in components:
        root=item.get("component_root")
        if type(root) is not int or root<0 or root in roots: raise ValueError("invalid/duplicate root")
        roots.add(root)
        m=component_matrix(item)
        for w in range(30):
            for h in range(2): aggregate[w][h]+=m[w][h]
        if sum(map(sum,m))>0: parsed.append((root,m))
    global_m=[[int(x) for x in row] for row in data["joint_global_30x2_decompositions"]]
    if aggregate!=global_m: raise ValueError("component matrices fail global 30x2 reconciliation")
    positive=[]; zero=[]
    for root,m in parsed:
        if mi_matrix(m)>1e-15: positive.append((root,m))
        else: zero.append((root,m))
    result={"global":metrics(parsed),
            "positive_local_MI_group":metrics(positive),
            "zero_local_MI_complement":metrics(zero),
            "partition":{"components_with_positive_C8":len(parsed),
                         "positive_local_MI_components":len(positive),
                         "zero_local_MI_components":len(zero),
                         "zero_C8_components":len(components)-len(parsed)}}
    for name,entry in result.items():
        if name=="partition": continue
        if abs(entry["chain_rule_residual_bits"])>1e-12:
            raise ValueError(f"chain rule residual exceeds tolerance for {name}")
    if abs(result["zero_local_MI_complement"]["I_W_H_given_C_bits"])>1e-12:
        raise ValueError("zero-MI complement has nonzero conditional MI")
    return {"status":"validated","tolerance_bits":1e-12,**result,
            "interpretation_limit":"Exact information-theoretic decomposition of the finite labelled census, weighted by raw decomposition counts. Components are not IID samples; no causal or topological-invariance inference."}

def main():
    p=argparse.ArgumentParser(); p.add_argument("input",type=Path); p.add_argument("--output",type=Path); a=p.parse_args()
    rendered=json.dumps(analyze(json.loads(a.input.read_text())),indent=2,sort_keys=True)+"\n"
    if a.output: a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(rendered)
    else: print(rendered,end="")
if __name__=="__main__": main()
