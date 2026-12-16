#!/usr/bin/env python3
"""KL row contributions to I(W;C|H=h), AH.7.8."""
from __future__ import annotations
import argparse, json, math
from pathlib import Path

LABELS=["{1,4}","{2,3}"]
D8_CLASSES=["00000000","00000001","00000011","00000101","00000111","00001001","00001011","00001111","00010001","00010011","00010101","00010111","00011011","00011111","00100101","00100111","00101011","00101101","00101111","00110011","00110111","00111111","01010101","01010111","01011011","01011111","01101111","01110111","01111111","11111111"]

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
    return entropy(rows)+entropy(cols)-entropy([x for row in matrix for x in row])

def row_kl_contributions(matrix):
    total=sum(map(sum,matrix))
    if not total: return [0.0 for _ in matrix]
    nrows=len(matrix); ncols=len(matrix[0]) if matrix else 0
    row_totals=[sum(row) for row in matrix]
    col_totals=[sum(matrix[w][c] for w in range(nrows)) for c in range(ncols)]
    result=[]
    for w,row in enumerate(matrix):
        value=0.0
        for c,n in enumerate(row):
            if n:
                value+=(n/total)*math.log2((n*total)/(row_totals[w]*col_totals[c]))
        result.append(value)
    return result

def signed_cell_contributions(matrix):
    total=sum(map(sum,matrix))
    if not total: return []
    nrows=len(matrix); ncols=len(matrix[0]) if matrix else 0
    row_totals=[sum(row) for row in matrix]
    col_totals=[sum(matrix[w][c] for w in range(nrows)) for c in range(ncols)]
    return [[(n/total)*math.log2((n*total)/(row_totals[w]*col_totals[c]))
             if n else 0.0 for c,n in enumerate(row)] for w,row in enumerate(matrix)]

def parse_component(item):
    m=[[0,0] for _ in range(30)]; seen=set()
    for idx,raw in item.get("cells",[]):
        if type(idx) is not int or not 0<=idx<60 or idx in seen:
            raise ValueError("invalid or duplicate sparse cell")
        seen.add(idx); n=int(raw)
        if n<=0: raise ValueError("nonpositive sparse count")
        m[idx//2][idx%2]=n
    c8=item.get("C8_total")
    if type(c8) is not int or c8<0 or sum(map(sum,m))!=4*c8:
        raise ValueError("component total does not reconcile with C8")
    return m

def analyze_group(items):
    total=sum(sum(map(sum,m)) for _,m in items)
    if total<=0: raise ValueError("empty component group")
    results=[]
    for h in range(2):
        matrix=[[m[w][h] for _,m in items] for w in range(30)]
        h_total=sum(map(sum,matrix))
        if not h_total:
            results.append({"holonomy":LABELS[h],"raw_decompositions":0,
                "I_W_C_given_h_bits":None,"row_contribution_sum_bits":0.0,
                "reconciliation_residual_bits":0.0,"d8_contributions":[]})
            continue
        contributions=row_kl_contributions(matrix)
        mi=mi_matrix(matrix)
        row_totals=[sum(row) for row in matrix]
        component_counts=[sum(matrix[w][c] for w in range(30)) for c in range(len(items))]
        cell_values=signed_cell_contributions(matrix)
        records=[]
        for w,k in enumerate(contributions):
            if row_totals[w]:
                present=sum(1 for c in range(len(items)) if matrix[w][c])
                signed=[cell_values[w][c] for c in range(len(items)) if matrix[w][c]]
                records.append({
                    "class_index":w,
                    "canonical_word":D8_CLASSES[w],
                    "raw_decompositions":row_totals[w],
                    "fraction_within_h":row_totals[w]/h_total,
                    "components_with_positive_mass":present,
                    "KL_contribution_bits":k,
                    "share_of_conditional_MI":k/mi if abs(mi)>1e-15 else None,
                    "positive_cell_contribution_sum_bits":sum(x for x in signed if x>0),
                    "negative_cell_contribution_sum_bits":sum(x for x in signed if x<0),
                    "positive_component_cells":sum(1 for x in signed if x>0),
                    "negative_component_cells":sum(1 for x in signed if x<0)
                })
        records.sort(key=lambda x:x["class_index"])
        residual=sum(contributions)-mi
        if abs(residual)>1e-12: raise ValueError(f"KL row contributions fail to sum for {LABELS[h]}: {residual}")
        results.append({
            "holonomy":LABELS[h],"raw_decompositions":h_total,
            "I_W_C_given_h_bits":mi,"row_contribution_sum_bits":sum(contributions),
            "reconciliation_residual_bits":residual,
            "d8_contributions":records,
            "largest_positive":[x for x in sorted(records,key=lambda x:(-x["KL_contribution_bits"],x["class_index"])) if x["KL_contribution_bits"]>0][:10],
            "most_negative":[x for x in sorted(records,key=lambda x:(x["KL_contribution_bits"],x["class_index"])) if x["KL_contribution_bits"]<0][:10],
            "largest_absolute":[x for x in sorted(records,key=lambda x:(-abs(x["KL_contribution_bits"]),x["class_index"]))][:10]
        })
    return {"component_count":len(items),"raw_decompositions":total,
            "I_W_C_given_H_bits":sum(x["raw_decompositions"]/total*x["I_W_C_given_h_bits"] for x in results if x["raw_decompositions"]),
            "holonomy_strata":results}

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
    results={name:analyze_group(items) for name,items in groups.items()}
    # AH.7.7 conditional MI and AH.7.6 chain-rule cross-checks.
    for name,items in groups.items():
        r=results[name]; total=r["raw_decompositions"]
        for h,hs in enumerate(r["holonomy_strata"]):
            if hs["raw_decompositions"]:
                mat=[[m[w][h] for _,m in items] for w in range(30)]
                if abs(hs["I_W_C_given_h_bits"]-mi_matrix(mat))>1e-12:
                    raise ValueError(f"AH.7.7 conditional MI mismatch in {name}/{LABELS[h]}")
        conditional=r["I_W_C_given_H_bits"]
        if abs(conditional-sum(x["raw_decompositions"]/total*x["I_W_C_given_h_bits"] for x in r["holonomy_strata"] if x["raw_decompositions"]))>1e-12:
            raise ValueError(f"weighted conditional MI mismatch in {name}")
    return {"status":"validated","source_census":"AH.7.1 fixed input (run 49803451685; artifact 17008002286)",
        "tolerance_bits":1e-12,
        "partition":{"components_with_positive_C8":len(all_items),"positive_local_MI_components":len(positive),
                     "zero_local_MI_components":len(zero),"zero_C8_components":len(raw)-len(all_items)},
        "groups":results,
        "interpretation_limit":"Exact KL decomposition of the finite empirical census weighted by raw decomposition counts; row contributions may be negative and are not probabilities, causal effects, or topological invariants."}

def main():
    p=argparse.ArgumentParser(); p.add_argument("input",type=Path); p.add_argument("--output",type=Path); a=p.parse_args()
    out=json.dumps(analyze(json.loads(a.input.read_text())),indent=2,sort_keys=True)+"\n"
    if a.output: a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(out)
    else: print(out,end="")
if __name__=="__main__": main()
