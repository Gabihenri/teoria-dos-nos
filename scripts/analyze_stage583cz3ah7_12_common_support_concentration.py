#!/usr/bin/env python3
"""Concentration and direction of KL redistribution on common support, AH.7.12."""
from __future__ import annotations
import argparse, json, math
from pathlib import Path

LABELS=["{1,4}","{2,3}"]
D8_CLASSES=["00000000","00000001","00000011","00000101","00000111","00001001","00001011","00001111","00010001","00010011","00010101","00010111","00011011","00011111","00100101","00100111","00101011","00101101","00101111","00110011","00110111","00111111","01010101","01010111","01011011","01011111","01101111","01110111","01111111","11111111"]
TOP_K=(1,5,10,25)

def entropy(values):
    s=sum(values)
    return -sum((x/s)*math.log2(x/s) for x in values if x>0) if s>0 else 0.0

def weighted_quantile(values,weights,q):
    if len(values)!=len(weights) or not values: return None
    total=sum(weights)
    if total<=0: return None
    pairs=sorted(zip(values,weights),key=lambda x:x[0])
    threshold=q*total; cumulative=0.0
    for value,weight in pairs:
        cumulative+=weight
        if cumulative>=threshold: return value
    return pairs[-1][0]

def concentration(values,roots):
    total=sum(values)
    if total<=0:
        return {"support_count":0,"total_discrepancy_mass":0.0,"top_k_shares":{str(k):None for k in TOP_K},
          "entropy_bits":None,"effective_components_2_power_H":None,"largest_component":None,"top_components":[]}
    pairs=sorted(((v,roots[i]) for i,v in enumerate(values) if v>0),key=lambda z:(-z[0],z[1]))
    probs=[v/total for v,_ in pairs]; h=entropy(probs)
    return {"support_count":len(pairs),"total_discrepancy_mass":total,
      "top_k_shares":{str(k):sum(v for v,_ in pairs[:k])/total for k in TOP_K},
      "entropy_bits":h,"effective_components_2_power_H":2**h,
      "largest_component":{"component_root":pairs[0][1],"discrepancy_mass":pairs[0][0]},
      "top_components":[{"component_root":root,"discrepancy_mass":v} for v,root in pairs[:10]]}

def analyze_common_support(x,y,roots):
    if len(x)!=len(y) or len(x)!=len(roots): raise ValueError("universe mismatch")
    sx,sy=sum(x),sum(y)
    A={i for i,v in enumerate(x) if v>0}; B={i for i,v in enumerate(y) if v>0}; I=sorted(A&B)
    base={"support_a":len(A),"support_b":len(B),"common_support":len(I),
      "mass_fraction_in_common_support":{LABELS[0]:None,LABELS[1]:None}}
    if sx<=0 or sy<=0 or not I:
        return {**base,"defined":False,"reason":"zero full mass or empty common support",
          "conditional_metrics":None,"directional_discrepancy":None,"log2_ratio_weighted_quantiles":None}
    p=[x[i]/sx for i in range(len(x))]; q=[y[i]/sy for i in range(len(y))]
    pI=sum(p[i] for i in I); qI=sum(q[i] for i in I)
    pc=[p[i]/pI for i in I]; qc=[q[i]/qI for i in I]
    delta=[a-b for a,b in zip(pc,qc)]
    discrepancy=[abs(d)/2 for d in delta]
    tv=sum(discrepancy)
    overlap=sum(min(a,b) for a,b in zip(pc,qc))
    bc=sum(math.sqrt(a*b) for a,b in zip(pc,qc))
    na=math.sqrt(sum(a*a for a in pc)); nb=math.sqrt(sum(b*b for b in qc))
    cosine=sum(a*b for a,b in zip(pc,qc))/(na*nb) if na and nb else None
    plus=[max(d,0.0)/2 for d in delta]
    minus=[max(-d,0.0)/2 for d in delta]
    roots_i=[roots[i] for i in I]
    log_ratios=[math.log2(a/b) for a,b in zip(pc,qc)]
    posmass=sum(plus); negmass=sum(minus)
    if abs(posmass-tv)>1e-12 or abs(negmass-tv)>1e-12:
        raise ValueError("directional discrepancy does not reconcile with conditional TV")
    return {**base,"defined":True,
      "mass_fraction_in_common_support":{LABELS[0]:pI,LABELS[1]:qI},
      "conditional_metrics":{"total_variation_distance":tv,"weighted_overlap":overlap,
        "bhattacharyya_coefficient":bc,"cosine_similarity":cosine},
      "directional_discrepancy":{"positive_delta_means_more_mass_in_holonomy":LABELS[0],
        "negative_delta_means_more_mass_in_holonomy":LABELS[1],
        "components_delta_positive":sum(d>0 for d in delta),
        "components_delta_negative":sum(d<0 for d in delta),
        "components_delta_zero":sum(d==0 for d in delta),
        "H_1_4_excess":concentration(plus,roots_i),
        "H_2_3_excess":concentration(minus,roots_i),
        "reconciliation":{"positive_direction_mass":posmass,"negative_direction_mass":negmass,
          "conditional_TV":tv,"positive_residual":posmass-tv,"negative_residual":negmass-tv}},
      "log2_ratio_weighted_quantiles":{"weight":"absolute discrepancy |p'_c-q'_c|/2",
        "minimum":min(log_ratios),"q10":weighted_quantile(log_ratios,discrepancy,.10),
        "median":weighted_quantile(log_ratios,discrepancy,.50),"q90":weighted_quantile(log_ratios,discrepancy,.90),
        "maximum":max(log_ratios),
        "largest_absolute_log2_ratio":max(abs(v) for v in log_ratios)}}

def entropy_counts(values):
    s=sum(values)
    return -sum((v/s)*math.log2(v/s) for v in values if v>0) if s else 0.0

def mi_matrix(matrix):
    total=sum(map(sum,matrix))
    if not total:return 0.0
    rows=[sum(r) for r in matrix]; cols=[sum(matrix[w][c] for w in range(len(matrix))) for c in range(len(matrix[0]))]
    return entropy_counts(rows)+entropy_counts(cols)-entropy_counts([v for row in matrix for v in row])

def cell_term(n,total,row,col):
    return (n/total)*math.log2((n*total)/(row*col)) if n else 0.0

def signed_terms(items):
    terms=[[[0.0 for _ in items] for _ in range(30)] for _ in range(2)]; totals=[]
    for h in range(2):
        row=[sum(m[w][h] for _,m in items) for w in range(30)]
        col=[sum(m[w][h] for w in range(30)) for _,m in items]
        total=sum(row); totals.append(total)
        if total:
            for w in range(30):
                for c,(_,m) in enumerate(items): terms[h][w][c]=cell_term(m[w][h],total,row[w],col[c])
    return terms,totals

def group_analysis(items):
    terms,totals=signed_terms(items); roots=[root for root,_ in items]; classes=[]
    for w in range(30):
        a,b=terms[0][w],terms[1][w]
        if not any(v!=0 for v in a+b): continue
        signs={}
        for name,xa,xb in (("positive", [max(v,0) for v in a],[max(v,0) for v in b]),
                           ("negative_absolute",[max(-v,0) for v in a],[max(-v,0) for v in b])):
            signs[name]=analyze_common_support(xa,xb,roots)
        classes.append({"class_index":w,"canonical_word":D8_CLASSES[w],"signs":signs,
          "net_KL_contribution_bits_by_holonomy":{LABELS[0]:sum(a),LABELS[1]:sum(b)}})
    mi={}
    for h in range(2):
        mat=[[m[w][h] for _,m in items] for w in range(30)]
        mi[LABELS[h]]=mi_matrix(mat) if totals[h] else None
        if totals[h] and abs(sum(sum(terms[h][w]) for w in range(30))-mi[LABELS[h]])>1e-12:
            raise ValueError("KL contribution reconciliation failure")
    return {"component_count":len(items),"I_W_C_given_h_bits":mi,"classes":classes}

def analyze(data):
    raw=data.get("joint_by_component_decompositions")
    if not isinstance(raw,list) or len(raw)!=data.get("components_with_paths"): raise ValueError("component count mismatch")
    roots=set(); items=[]; agg=[[0,0] for _ in range(30)]
    for item in raw:
        root=item.get("component_root")
        if type(root) is not int or root<0 or root in roots: raise ValueError("invalid/duplicate root")
        roots.add(root); m=[[0,0] for _ in range(30)]; seen=set()
        for idx,val in item.get("cells",[]):
            if type(idx) is not int or not 0<=idx<60 or idx in seen: raise ValueError("invalid sparse cell")
            seen.add(idx); n=int(val)
            if n<=0: raise ValueError("nonpositive count")
            m[idx//2][idx%2]=n
        c8=item.get("C8_total")
        if type(c8) is not int or c8<0 or sum(map(sum,m))!=4*c8: raise ValueError("C8 reconciliation failure")
        for w in range(30):
            for h in range(2): agg[w][h]+=m[w][h]
        if sum(map(sum,m)): items.append((root,m))
    gm=[[int(v) for v in row] for row in data["joint_global_30x2_decompositions"]]
    if agg!=gm: raise ValueError("global matrix mismatch")
    positive=[]; zero=[]
    for item in items: (positive if mi_matrix(item[1])>1e-15 else zero).append(item)
    groups={"global":items,"positive_local_MI_group":positive,"zero_local_MI_complement":zero}
    return {"status":"validated","source_census":"AH.7.1 fixed input (run 49803451685; artifact 17008002286)",
      "partition":{"components_with_positive_C8":len(items),"positive_local_MI_components":len(positive),
        "zero_local_MI_components":len(zero),"zero_C8_components":len(raw)-len(items)},
      "definition":"Within the common nonzero support, each holonomy profile is renormalized; component discrepancy is |p'_c-q'_c|/2. Positive/negative directional discrepancy masses each sum to conditional TV.",
      "groups":{name:group_analysis(group) for name,group in groups.items()},
      "interpretation_limit":"Descriptive concentration of conditional profile differences in a finite empirical census; not IID inference, significance, causality, or a topological invariant."}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("input",type=Path); ap.add_argument("--output",type=Path)
    args=ap.parse_args(); payload=json.dumps(analyze(json.loads(args.input.read_text())),indent=2,sort_keys=True)+"\n"
    if args.output: args.output.parent.mkdir(parents=True,exist_ok=True); args.output.write_text(payload)
    else: print(payload,end="")
if __name__=="__main__": main()
