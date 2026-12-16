#!/usr/bin/env python3
"""Component concentration of signed KL cell terms, AH.7.9."""
from __future__ import annotations
import argparse, hashlib, json, math
from pathlib import Path

LABELS=["{1,4}","{2,3}"]
D8_CLASSES=["00000000","00000001","00000011","00000101","00000111","00001001","00001011","00001111","00010001","00010011","00010101","00010111","00011011","00011111","00100101","00100111","00101011","00101101","00101111","00110011","00110111","00111111","01010101","01010111","01011011","01011111","01101111","01110111","01111111","11111111"]
TOP_K=(1,5,10,25,100)

def entropy(values):
    total=sum(values)
    if total<=0: return 0.0
    return -sum((x/total)*math.log2(x/total) for x in values if x>0)

def mi_matrix(matrix):
    total=sum(map(sum,matrix))
    if not total: return 0.0
    rows=[sum(r) for r in matrix]
    cols=[sum(matrix[w][c] for w in range(len(matrix))) for c in range(len(matrix[0]))]
    return entropy(rows)+entropy(cols)-entropy([x for row in matrix for x in row])

def cell_term(n, total, row_total, col_total):
    if not n: return 0.0
    return (n/total)*math.log2((n*total)/(row_total*col_total))

def concentration(positive_values, negative_values, component_roots):
    positives=sorted(positive_values,reverse=True)
    negatives=sorted(negative_values)
    positive_mass=sum(positives)
    negative_mass=sum(negatives)
    normalized=[x/positive_mass for x in positives] if positive_mass else []
    h=entropy(normalized)
    top={str(k):sum(positives[:k])/positive_mass if positive_mass else None for k in TOP_K}
    return {
      "components_with_positive_contribution":len(positives),
      "components_with_negative_contribution":len(negatives),
      "components_with_nonzero_contribution":len(positives)+len(negatives),
      "components_with_zero_contribution":len(component_roots)-len(positives)-len(negatives),
      "positive_contribution_mass_bits":positive_mass,
      "negative_contribution_mass_bits":negative_mass,
      "net_contribution_bits":positive_mass+negative_mass,
      "positive_mass_top_k_shares":top,
      "positive_mass_entropy_bits":h if positive_mass else None,
      "effective_positive_components_2_power_H":2**h if positive_mass else None,
      "largest_positive_component_contribution_bits":positives[0] if positives else None,
      "largest_positive_component_share_of_positive_mass":positives[0]/positive_mass if positives and positive_mass else None,
      "most_negative_component_contribution_bits":negatives[0] if negatives else None,
      "most_negative_component_share_of_negative_mass":negatives[0]/negative_mass if negatives and negative_mass else None,
      "top_positive_component_roots":[{"component_root":component_roots[i],"contribution_bits":v} for v,i in sorted(zip(positives,[i for i,v in enumerate(positive_values) if v>0]),reverse=True)[:0]]
    }

def analyze_group(items):
    total=sum(sum(map(sum,m)) for _,m in items)
    if total<=0: raise ValueError("empty component group")
    roots=[root for root,_ in items]
    strata=[]
    for h in range(2):
        matrix=[[m[w][h] for _,m in items] for w in range(30)]
        h_total=sum(map(sum,matrix))
        if not h_total:
            strata.append({"holonomy":LABELS[h],"raw_decompositions":0,"I_W_C_given_h_bits":None,
                           "classes":[],"row_contribution_sum_bits":0.0,"reconciliation_residual_bits":0.0})
            continue
        row_totals=[sum(row) for row in matrix]
        col_totals=[sum(matrix[w][c] for w in range(30)) for c in range(len(items))]
        by_class=[]
        for w in range(30):
            terms=[cell_term(matrix[w][c],h_total,row_totals[w],col_totals[c])
                   for c in range(len(items)) if matrix[w][c]]
            # Retain zero terms only implicitly; absent cells have exact contribution zero.
            pos=[(v,roots[c]) for c,v in enumerate([cell_term(matrix[w][j],h_total,row_totals[w],col_totals[j]) for j in range(len(items))]) if v>0]
            neg=[(v,roots[c]) for c,v in enumerate([cell_term(matrix[w][j],h_total,row_totals[w],col_totals[j]) for j in range(len(items))]) if v<0]
            k=sum(terms)
            if row_totals[w]:
                positive_values=[v for v,_ in pos]
                negative_values=[v for v,_ in neg]
                pos_sorted=sorted(pos,key=lambda x:(-x[0],x[1]))
                neg_sorted=sorted(neg,key=lambda x:(x[0],x[1]))
                positive_mass=sum(positive_values); negative_mass=sum(negative_values)
                pnorm=[v/positive_mass for v in positive_values] if positive_mass else []
                ph=entropy(pnorm) if positive_mass else None
                by_class.append({
                  "class_index":w,"canonical_word":D8_CLASSES[w],"raw_decompositions":row_totals[w],
                  "KL_contribution_bits":k,"positive_cell_contribution_sum_bits":positive_mass,
                  "negative_cell_contribution_sum_bits":negative_mass,
                  "components_with_positive_contribution":len(pos),
                  "components_with_negative_contribution":len(neg),
                  "components_with_nonzero_contribution":len(pos)+len(neg),
                  "components_with_zero_contribution":len(items)-len(pos)-len(neg),
                  "positive_mass_top_k_shares":{str(k0):sum(v for v,_ in pos_sorted[:k0])/positive_mass if positive_mass else None for k0 in TOP_K},
                  "positive_mass_entropy_bits":ph,
                  "effective_positive_components_2_power_H":2**ph if ph is not None else None,
                  "largest_positive_component":{"component_root":pos_sorted[0][1],"contribution_bits":pos_sorted[0][0]} if pos_sorted else None,
                  "most_negative_component":{"component_root":neg_sorted[0][1],"contribution_bits":neg_sorted[0][0]} if neg_sorted else None,
                  "top_5_positive_components":[{"component_root":root,"contribution_bits":v} for v,root in pos_sorted[:5]],
                  "top_5_negative_components":[{"component_root":root,"contribution_bits":v} for v,root in neg_sorted[:5]]
                })
        mi=mi_matrix(matrix)
        row_sum=sum(x["KL_contribution_bits"] for x in by_class)
        residual=row_sum-mi
        if abs(residual)>1e-12: raise ValueError(f"component KL does not reconcile for {LABELS[h]}: {residual}")
        strata.append({"holonomy":LABELS[h],"raw_decompositions":h_total,"I_W_C_given_h_bits":mi,
                       "classes":by_class,"row_contribution_sum_bits":row_sum,
                       "reconciliation_residual_bits":residual})
    weighted=sum(s["raw_decompositions"]/total*s["I_W_C_given_h_bits"] for s in strata if s["raw_decompositions"])
    return {"component_count":len(items),"raw_decompositions":total,
            "I_W_C_given_H_bits":weighted,"holonomy_strata":strata}

def analyze(data):
    raw=data.get("joint_by_component_decompositions")
    if not isinstance(raw,list) or len(raw)!=data.get("components_with_paths"):
        raise ValueError("component count mismatch")
    roots=set(); items=[]; agg=[[0,0] for _ in range(30)]
    for item in raw:
        root=item.get("component_root")
        if type(root) is not int or root<0 or root in roots: raise ValueError("invalid/duplicate component root")
        roots.add(root); m=[[0,0] for _ in range(30)]; seen=set()
        for idx,value in item.get("cells",[]):
            if type(idx) is not int or not 0<=idx<60 or idx in seen: raise ValueError("invalid/duplicate sparse cell")
            seen.add(idx); n=int(value)
            if n<=0: raise ValueError("nonpositive sparse count")
            m[idx//2][idx%2]=n
        c8=item.get("C8_total")
        if type(c8) is not int or c8<0 or sum(map(sum,m))!=4*c8: raise ValueError("component C8 reconciliation failure")
        for w in range(30):
            for h in range(2): agg[w][h]+=m[w][h]
        if sum(map(sum,m)): items.append((root,m))
    global_matrix=[[int(x) for x in row] for row in data["joint_global_30x2_decompositions"]]
    if agg!=global_matrix: raise ValueError("component matrices fail global 30x2 reconciliation")
    positive=[]; zero=[]
    for root,m in items:
        (positive if mi_matrix(m)>1e-15 else zero).append((root,m))
    groups={"global":items,"positive_local_MI_group":positive,"zero_local_MI_complement":zero}
    results={name:analyze_group(group) for name,group in groups.items()}
    for name,result in results.items():
        total=result["raw_decompositions"]
        for h,s in enumerate(result["holonomy_strata"]):
            if s["raw_decompositions"]:
                expected=mi_matrix([[m[w][h] for _,m in groups[name]] for w in range(30)])
                if abs(expected-s["I_W_C_given_h_bits"])>1e-12: raise ValueError("AH.7.7 conditional MI mismatch")
        weighted=sum(s["raw_decompositions"]/total*s["I_W_C_given_h_bits"] for s in result["holonomy_strata"] if s["raw_decompositions"])
        if abs(weighted-result["I_W_C_given_H_bits"])>1e-12: raise ValueError("weighted MI mismatch")
    return {"status":"validated","source_census":"AH.7.1 fixed input (run 49803451685; artifact 17008002286)",
      "tolerance_bits":1e-12,
      "partition":{"components_with_positive_C8":len(items),"positive_local_MI_components":len(positive),
                   "zero_local_MI_components":len(zero),"zero_C8_components":len(raw)-len(items)},
      "concentration_definition":"Top-k shares and entropy are computed only on positive cell contributions. Negative cell terms are reported separately; no concentration index is applied to signed net values.",
      "groups":results,
      "interpretation_limit":"Exact decomposition of a finite empirical census weighted by raw decomposition counts; not causal evidence, IID inference, or a topological invariant."}

def main():
    parser=argparse.ArgumentParser(); parser.add_argument("input",type=Path); parser.add_argument("--output",type=Path)
    args=parser.parse_args(); payload=json.dumps(analyze(json.loads(args.input.read_text())),indent=2,sort_keys=True)+"\n"
    if args.output: args.output.parent.mkdir(parents=True,exist_ok=True); args.output.write_text(payload)
    else: print(payload,end="")
if __name__=="__main__": main()
