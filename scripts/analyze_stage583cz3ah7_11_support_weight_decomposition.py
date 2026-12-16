#!/usr/bin/env python3
"""Support-versus-weight decomposition of cross-holonomy KL profiles, AH.7.11."""
from __future__ import annotations
import argparse, json, math
from pathlib import Path

LABELS=["{1,4}","{2,3}"]
D8_CLASSES=["00000000","00000001","00000011","00000101","00000111","00001001","00001011","00001111","00010001","00010011","00010101","00010111","00011011","00011111","00100101","00100111","00101011","00101101","00101111","00110011","00110111","00111111","01010101","01010111","01011011","01011111","01101111","01110111","01111111","11111111"]
EPS=1e-15

def entropy(values):
    total=sum(values)
    return -sum((x/total)*math.log2(x/total) for x in values if x>0) if total>0 else 0.0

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
        rank=((i+1)+j)/2.0
        for k in range(i,j): out[order[k]]=rank
        i=j
    return out

def spearman(a,b):
    if len(a)!=len(b) or len(a)<2: return None
    ra,rb=ranks(a),ranks(b); ma=sum(ra)/len(ra); mb=sum(rb)/len(rb)
    da=[x-ma for x in ra]; db=[x-mb for x in rb]
    va=sum(x*x for x in da); vb=sum(x*x for x in db)
    if va==0 or vb==0: return None
    return sum(x*y for x,y in zip(da,db))/math.sqrt(va*vb)

def normalized_metrics(p,q):
    if not p or not q: return {"weighted_overlap":None,"total_variation_distance":None,
      "bhattacharyya_coefficient":None,"cosine_similarity":None,"spearman_rank_correlation":None}
    overlap=sum(min(x,y) for x,y in zip(p,q))
    tv=0.5*sum(abs(x-y) for x,y in zip(p,q))
    bc=sum(math.sqrt(x*y) for x,y in zip(p,q))
    na=math.sqrt(sum(x*x for x in p)); nb=math.sqrt(sum(y*y for y in q))
    cosine=sum(x*y for x,y in zip(p,q))/(na*nb) if na and nb else None
    return {"weighted_overlap":overlap,"total_variation_distance":tv,
      "bhattacharyya_coefficient":bc,"cosine_similarity":cosine,
      "spearman_rank_correlation":spearman(p,q)}

def profile_decomposition(x,y):
    """Compare nonnegative masses on a shared component universe."""
    if len(x)!=len(y): raise ValueError("profile universes differ")
    sx=sum(x); sy=sum(y)
    A={i for i,v in enumerate(x) if v>0}; B={i for i,v in enumerate(y) if v>0}
    I=A&B; only_a=A-B; only_b=B-A
    result={"raw_mass_bits":{LABELS[0]:sx,LABELS[1]:sy},
      "support":{"size_a":len(A),"size_b":len(B),"intersection":len(I),
        "exclusive_a":len(only_a),"exclusive_b":len(only_b),
        "jaccard":len(I)/len(A|B) if A|B else None,
        "coverage_of_a_by_b":len(I)/len(A) if A else None,
        "coverage_of_b_by_a":len(I)/len(B) if B else None}}
    if sx<=0 or sy<=0:
        result.update({"defined":False,"reason":"at least one full profile has zero mass",
          "intersection_mass_fraction":{LABELS[0]:None,LABELS[1]:None},
          "exclusive_mass_fraction":{LABELS[0]:None,LABELS[1]:None},
          "global_metrics":normalized_metrics([],[]),
          "shared_support_conditional":None,"tv_decomposition":None})
        return result
    p=[v/sx for v in x]; q=[v/sy for v in y]
    pI=min(1.0,max(0.0,sum(p[i] for i in I))); qI=min(1.0,max(0.0,sum(q[i] for i in I)))
    pE=max(0.0,1-pI); qE=max(0.0,1-qI)
    global_m=normalized_metrics(p,q)
    # Shared-support conditional profiles compare only relative weights among shared components.
    cond=None
    if pI>EPS and qI>EPS:
        pc=[p[i]/pI for i in sorted(I)]; qc=[q[i]/qI for i in sorted(I)]
        cond={"mass_fraction_before_conditioning":{LABELS[0]:pI,LABELS[1]:qI},
              "metrics":normalized_metrics(pc,qc)}
    else:
        cond={"mass_fraction_before_conditioning":{LABELS[0]:pI,LABELS[1]:qI},
              "metrics":None,"reason":"shared-support mass is zero for at least one profile"}
    # TV = 1/2*(exclusive mass A + exclusive mass B + L1 difference on shared support).
    shared_l1=sum(abs(p[i]-q[i]) for i in I)
    exclusive_half=0.5*(pE+qE)
    shared_half=0.5*shared_l1
    tv_reconstructed=exclusive_half+shared_half
    tv=global_m["total_variation_distance"]
    result.update({"defined":True,
      "intersection_mass_fraction":{LABELS[0]:pI,LABELS[1]:qI},
      "exclusive_mass_fraction":{LABELS[0]:pE,LABELS[1]:qE},
      "global_metrics":global_m,
      "shared_support_conditional":cond,
      "tv_decomposition":{"exclusive_support_component":exclusive_half,
        "shared_support_redistribution_component":shared_half,
        "shared_support_l1_difference":shared_l1,
        "reconstructed_total_variation":tv_reconstructed,
        "total_variation":tv,"reconciliation_residual":tv_reconstructed-tv}})
    if abs(tv_reconstructed-tv)>1e-12: raise ValueError("TV support/weight decomposition failed")
    if abs(tv-(1-global_m["weighted_overlap"]))>1e-12: raise ValueError("TV != 1 - overlap")
    return result

def signed_terms(items):
    terms=[[[0.0 for _ in items] for _ in range(30)] for _ in range(2)]
    totals=[]
    for h in range(2):
        row=[sum(m[w][h] for _,m in items) for w in range(30)]
        col=[sum(m[w][h] for w in range(30)) for _,m in items]
        total=sum(row); totals.append(total)
        if total:
            for w in range(30):
                for c,(_,m) in enumerate(items):
                    terms[h][w][c]=cell_term(m[w][h],total,row[w],col[c])
    return terms,totals

def analyze_group(items):
    terms,totals=signed_terms(items); records=[]
    for w in range(30):
        a,b=terms[0][w],terms[1][w]
        if not any(v!=0 for v in a+b): continue
        pos=profile_decomposition([max(v,0.0) for v in a],[max(v,0.0) for v in b])
        neg=profile_decomposition([max(-v,0.0) for v in a],[max(-v,0.0) for v in b])
        records.append({"class_index":w,"canonical_word":D8_CLASSES[w],
          "net_KL_contribution_bits_by_holonomy":{LABELS[0]:sum(a),LABELS[1]:sum(b)},
          "positive_terms":pos,"negative_absolute_terms":neg})
    mi=[]
    for h in range(2):
        matrix=[[m[w][h] for _,m in items] for w in range(30)]
        mi_h=mi_matrix(matrix) if totals[h] else None; mi.append(mi_h)
        ksum=sum(sum(terms[h][w]) for w in range(30))
        if totals[h] and abs(ksum-mi_h)>1e-12:
            raise ValueError(f"KL reconciliation failure {LABELS[h]}: {ksum-mi_h}")
    return {"component_count":len(items),"raw_decompositions_by_holonomy":dict(zip(LABELS,totals)),
      "I_W_C_given_h_bits":dict(zip(LABELS,mi)),"classes":records}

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
    if agg!=gm: raise ValueError("component matrices fail global reconciliation")
    positive=[]; zero=[]
    for root,m in items: (positive if mi_matrix(m)>1e-15 else zero).append((root,m))
    groups={"global":items,"positive_local_MI_group":positive,"zero_local_MI_complement":zero}
    return {"status":"validated","source_census":"AH.7.1 fixed input (run 49803451685; artifact 17008002286)",
      "tolerance_bits":1e-12,
      "partition":{"components_with_positive_C8":len(items),"positive_local_MI_components":len(positive),
        "zero_local_MI_components":len(zero),"zero_C8_components":len(raw)-len(items)},
      "decomposition_definition":{"normalized_vectors":"each holonomy vector normalized by its own total mass",
        "exclusive_component":"0.5*(mass_fraction_exclusive_A + mass_fraction_exclusive_B)",
        "shared_redistribution":"0.5*sum_shared(abs(p_c-q_c))",
        "identity":"TV = exclusive_support_component + shared_support_redistribution_component = 1 - weighted_overlap",
        "conditional_comparison":"profiles renormalized within the common nonzero support"},
      "groups":{name:analyze_group(group) for name,group in groups.items()},
      "interpretation_limit":"Descriptive identities over the finite empirical census weighted by raw decomposition counts; not IID inference, significance, causality, or a topological invariant."}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("input",type=Path); ap.add_argument("--output",type=Path)
    args=ap.parse_args(); payload=json.dumps(analyze(json.loads(args.input.read_text())),indent=2,sort_keys=True)+"\n"
    if args.output: args.output.parent.mkdir(parents=True,exist_ok=True); args.output.write_text(payload)
    else: print(payload,end="")
if __name__=="__main__": main()
