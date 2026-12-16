#!/usr/bin/env python3
"""Cross-holonomy alignment of signed KL component terms, AH.7.10."""
from __future__ import annotations
import argparse, json, math
from pathlib import Path

LABELS=["{1,4}","{2,3}"]
D8_CLASSES=["00000000","00000001","00000011","00000101","00000111","00001001","00001011","00001111","00010001","00010011","00010101","00010111","00011011","00011111","00100101","00100111","00101011","00101101","00101111","00110011","00110111","00111111","01010101","01010111","01011011","01011111","01101111","01110111","01111111","11111111"]

def entropy(values):
    s=sum(values)
    return -sum((x/s)*math.log2(x/s) for x in values if x>0) if s>0 else 0.0

def mi_matrix(matrix):
    total=sum(map(sum,matrix))
    if not total: return 0.0
    rows=[sum(r) for r in matrix]
    cols=[sum(matrix[w][c] for w in range(len(matrix))) for c in range(len(matrix[0]))]
    return entropy(rows)+entropy(cols)-entropy([x for row in matrix for x in row])

def cell_term(n,total,row,col):
    return (n/total)*math.log2((n*total)/(row*col)) if n else 0.0

def ranks(values):
    order=sorted(range(len(values)),key=lambda i:values[i])
    out=[0.0]*len(values); i=0
    while i<len(order):
        j=i+1
        while j<len(order) and values[order[j]]==values[order[i]]: j+=1
        avg=((i+1)+j)/2.0
        for k in range(i,j): out[order[k]]=avg
        i=j
    return out

def spearman(a,b):
    if len(a)!=len(b) or len(a)<2: return None
    ra,rb=ranks(a),ranks(b)
    ma,mb=sum(ra)/len(ra),sum(rb)/len(rb)
    da=[x-ma for x in ra]; db=[x-mb for x in rb]
    va=sum(x*x for x in da); vb=sum(x*x for x in db)
    if va==0 or vb==0: return None
    return sum(x*y for x,y in zip(da,db))/math.sqrt(va*vb)

def profile_metrics(a,b):
    """Symmetric metrics for nonnegative vectors; zeros remain in common universe."""
    sa={i for i,x in enumerate(a) if x>0}; sb={i for i,x in enumerate(b) if x>0}
    union=sa|sb; inter=sa&sb
    jaccard=len(inter)/len(union) if union else None
    suma,sumb=sum(a),sum(b)
    if suma<=0 or sumb<=0:
        overlap=bhattacharyya=cosine=None
    else:
        p=[x/suma for x in a]; q=[x/sumb for x in b]
        overlap=sum(min(x,y) for x,y in zip(p,q))
        bhattacharyya=sum(math.sqrt(x*y) for x,y in zip(p,q))
        na=math.sqrt(sum(x*x for x in p)); nb=math.sqrt(sum(y*y for y in q))
        cosine=sum(x*y for x,y in zip(p,q))/(na*nb) if na and nb else None
    return {"support_a":len(sa),"support_b":len(sb),"support_intersection":len(inter),
      "support_union":len(union),"support_jaccard":jaccard,
      "weighted_overlap":overlap,"bhattacharyya_coefficient":bhattacharyya,
      "cosine_similarity":cosine,"spearman_rank_correlation":spearman(a,b)}

def signed_terms(items):
    """Return per-class, per-component signed terms for each holonomy."""
    result=[[[0.0 for _ in items] for _ in range(30)] for _ in range(2)]
    totals=[]
    for h in range(2):
        row=[sum(m[w][h] for _,m in items) for w in range(30)]
        col=[sum(m[w][h] for w in range(30)) for _,m in items]
        total=sum(row); totals.append(total)
        if total:
            for w in range(30):
                for c,(_,m) in enumerate(items):
                    result[h][w][c]=cell_term(m[w][h],total,row[w],col[c])
    return result,totals

def group_analysis(items):
    terms,totals=signed_terms(items)
    classes=[]
    for w in range(30):
        a,b=terms[0][w],terms[1][w]
        if not any(x!=0 for x in a+b): continue
        pos_a=[max(x,0.0) for x in a]; pos_b=[max(x,0.0) for x in b]
        neg_a=[max(-x,0.0) for x in a]; neg_b=[max(-x,0.0) for x in b]
        nonzero_a=[i for i,x in enumerate(a) if x!=0]; nonzero_b=[i for i,x in enumerate(b) if x!=0]
        union=set(nonzero_a)|set(nonzero_b); inter=set(nonzero_a)&set(nonzero_b)
        net_a=sum(a); net_b=sum(b)
        classes.append({
          "class_index":w,"canonical_word":D8_CLASSES[w],
          "holonomy_1_4":{"positive_mass_bits":sum(pos_a),"negative_mass_bits":-sum(neg_a),
                         "net_KL_contribution_bits":net_a,"nonzero_component_count":len(nonzero_a)},
          "holonomy_2_3":{"positive_mass_bits":sum(pos_b),"negative_mass_bits":-sum(neg_b),
                         "net_KL_contribution_bits":net_b,"nonzero_component_count":len(nonzero_b)},
          "KL_contribution_bits_by_holonomy":{LABELS[0]:net_a,LABELS[1]:net_b},
          "nonzero_support_jaccard":len(inter)/len(union) if union else None,
          "nonzero_support_intersection":len(inter),"nonzero_support_union":len(union),
          "positive_profile_alignment":profile_metrics(pos_a,pos_b),
          "negative_absolute_profile_alignment":profile_metrics(neg_a,neg_b)
        })
    mi_by_h=[]
    for h in range(2):
        matrix=[[m[w][h] for _,m in items] for w in range(30)]
        mi_by_h.append(mi_matrix(matrix) if totals[h] else None)
        ksum=sum(sum(terms[h][w]) for w in range(30))
        if totals[h] and abs(ksum-mi_by_h[h])>1e-12:
            raise ValueError(f"KL reconciliation failure for {LABELS[h]}: {ksum-mi_by_h[h]}")
    return {"component_count":len(items),"raw_decompositions_by_holonomy":dict(zip(LABELS,totals)),
      "I_W_C_given_h_bits":dict(zip(LABELS,mi_by_h)),"classes":classes}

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
    gm=[[int(x) for x in row] for row in data["joint_global_30x2_decompositions"]]
    if agg!=gm: raise ValueError("component matrices fail global 30x2 reconciliation")
    positive=[]; zero=[]
    for root,m in items:
        (positive if mi_matrix(m)>1e-15 else zero).append((root,m))
    groups={"global":items,"positive_local_MI_group":positive,"zero_local_MI_complement":zero}
    results={name:group_analysis(group) for name,group in groups.items()}
    return {"status":"validated","source_census":"AH.7.1 fixed input (run 49803451685; artifact 17008002286)",
      "tolerance_bits":1e-12,
      "partition":{"components_with_positive_C8":len(items),"positive_local_MI_components":len(positive),
                   "zero_local_MI_components":len(zero),"zero_C8_components":len(raw)-len(items)},
      "metric_definitions":{"positive_profiles":"normalized positive cell contributions",
        "negative_profiles":"normalized absolute values of negative cell contributions",
        "zero_vectors":"normalized metrics and Spearman are null when undefined",
        "rank_ties":"average ranks"},
      "groups":results,
      "interpretation_limit":"Deterministic comparison over the finite empirical census weighted by raw decomposition counts; not IID inference, causal evidence, or a topological invariant."}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("input",type=Path); ap.add_argument("--output",type=Path)
    args=ap.parse_args(); payload=json.dumps(analyze(json.loads(args.input.read_text())),indent=2,sort_keys=True)+"\n"
    if args.output: args.output.parent.mkdir(parents=True,exist_ok=True); args.output.write_text(payload)
    else: print(payload,end="")
if __name__=="__main__": main()
