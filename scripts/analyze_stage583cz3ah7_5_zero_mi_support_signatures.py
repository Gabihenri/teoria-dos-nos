#!/usr/bin/env python3
"""Exact support-signature audit of the zero-local-MI, nonempty components."""
from __future__ import annotations
import argparse, json, math
from collections import defaultdict, Counter
from pathlib import Path

def mi(m):
    t = sum(map(sum, m))
    if not t: return 0.0
    rows = [sum(r) for r in m]
    cols = [sum(m[w][h] for w in range(30)) for h in range(2)]
    return sum((m[w][h] / t) * math.log2(m[w][h] * t / (rows[w] * cols[h]))
               for w in range(30) for h in range(2) if m[w][h])

def classes_d8():
    def canon(s):
        r=s[::-1]; n=len(s)
        return min([s[i:]+s[:i] for i in range(n)]+[r[i:]+r[:i] for i in range(n)])
    return sorted({canon(format(i,"08b")) for i in range(256)})

def analyze(data):
    components=data.get("joint_by_component_decompositions")
    if not isinstance(components,list) or len(components)!=data.get("components_with_paths"):
        raise ValueError("component count mismatch")
    words=classes_d8()
    aggregate=[[0,0] for _ in range(30)]
    roots=set(); empty=0; positive=0; zero_nonempty=0
    signatures=defaultdict(list)
    for item in components:
        root=item.get("component_root")
        if type(root) is not int or root<0 or root in roots: raise ValueError("invalid component root")
        roots.add(root)
        m=[[0,0] for _ in range(30)]; seen=set()
        for idx,raw in item.get("cells",[]):
            if type(idx) is not int or not 0<=idx<60 or idx in seen: raise ValueError("invalid sparse cell")
            seen.add(idx); n=int(raw)
            if n<=0: raise ValueError("nonpositive sparse count")
            m[idx//2][idx%2]=n
        c8=item.get("C8_total")
        if type(c8) is not int or sum(map(sum,m))!=4*c8: raise ValueError("local C8 mismatch")
        for w in range(30):
            for h in range(2): aggregate[w][h]+=m[w][h]
        if c8==0:
            empty+=1
            continue
        local_mi=mi(m)
        if local_mi>1e-15:
            positive+=1
            continue
        zero_nonempty+=1
        ws=tuple(w for w in range(30) if sum(m[w]))
        hs=tuple(h for h in range(2) if sum(m[w][h] for w in range(30)))
        matrix=tuple(tuple(m[w]) for w in ws)
        key=(ws,hs,matrix)
        signatures[key].append({"root":root,"C8_total":c8})
    global_m=[[int(x) for x in row] for row in data["joint_global_30x2_decompositions"]]
    if aggregate!=global_m: raise ValueError("component sum fails global 30x2 reconciliation")
    hist={x["canonical_word"]:int(x["cycles"])*4 for x in data.get("provenance_word_dihedral_histogram",[])}
    for w,word in enumerate(words):
        if sum(global_m[w])!=hist.get(word,0): raise ValueError("D8 marginal mismatch")
    profiles=[]
    for (ws,hs,matrix),items in signatures.items():
        row_profiles=[]
        for k,w in enumerate(ws):
            row_profiles.append({"canonical_word":words[w],"raw_cells":list(matrix[k])})
        profiles.append({
            "component_count":len(items),
            "D8_support":[words[w] for w in ws],
            "holonomy_support":["{1,4}" if h==0 else "{2,3}" for h in hs],
            "local_nonzero_rows":row_profiles,
            "C8_total_min":min(x["C8_total"] for x in items),
            "C8_total_max":max(x["C8_total"] for x in items),
            "C8_total_distribution":dict(sorted(Counter(x["C8_total"] for x in items).items())),
            "component_roots_first10":[x["root"] for x in sorted(items,key=lambda x:x["root"])[:10]]
        })
    profiles.sort(key=lambda x:(-x["component_count"],x["D8_support"]))
    if empty+zero_nonempty+positive!=len(components): raise ValueError("component partition does not close")
    return {
        "status":"validated","component_count":len(components),
        "C8_zero_components":empty,"C8_positive_zero_local_MI_components":zero_nonempty,
        "positive_local_MI_components":positive,
        "zero_MI_support_signatures":profiles,
        "support_pattern_count":len({(tuple(x["D8_support"]),tuple(x["holonomy_support"])) for x in profiles}),\n        "exact_matrix_signature_count":len(profiles),
        "interpretation_limit":"Exact support-pattern census for this finite labelled matrix. No IID, causal, or topological-invariance inference."
    }

def main():
    p=argparse.ArgumentParser(); p.add_argument("input",type=Path); p.add_argument("--output",type=Path); a=p.parse_args()
    out=json.dumps(analyze(json.loads(a.input.read_text())),indent=2,sort_keys=True)+"\n"
    if a.output: a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(out)
    else: print(out,end="")
if __name__=="__main__": main()
