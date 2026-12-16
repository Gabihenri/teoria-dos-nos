#!/usr/bin/env python3
"""Signed cancellation audit for exact-class x D8 KL terms, AH.7.21."""
from __future__ import annotations
import argparse,hashlib,json,math
from pathlib import Path
EXPECTED="22458ed3535cfdacafb4f2dabbe6a54809a35896dd2c1eafd55b56cb95a36cd8"
GROUPS=("global","positive_local_MI_group","zero_local_MI_complement")
HOLONOMIES=("{1,4}","{2,3}")
TOL=1e-12

def close(a,b,label):
    if abs(float(a)-float(b))>TOL: raise ValueError(f"{label}: {a} != {b}")
def vec30(v,label):
    if len(v)!=30: raise ValueError(f"{label}: expected 30 entries")
    out=[float(x) for x in v]
    if any(not math.isfinite(x) for x in out): raise ValueError(f"{label}: non-finite")
    return out
def split_signed(values):
    p=sum(x for x in values if x>0.0); n=sum(x for x in values if x<0.0); net=p+n
    if net < -TOL: raise ValueError(f"negative KL marginal: {net}")
    return {"positive_sum_bits":p,"negative_sum_bits":n,"net_KL_bits":net,
            "negative_mass_abs_bits":-n,"cancellation_fraction":(-n/p if p>0 else None)}
def weighted_split(strata):
    """Weight each stratum after splitting signs; never split a sign-mixed pooled vector."""
    p=sum(weight*sum(max(x,0.0) for x in values) for weight,values in strata)
    n=sum(weight*sum(min(x,0.0) for x in values) for weight,values in strata)
    net=p+n
    return {"positive_sum_bits":p,"negative_sum_bits":n,"net_KL_bits":net,
            "negative_mass_abs_bits":-n,"cancellation_fraction":(-n/p if p>0 else None)}
def audit(data):
    if data.get("status")!="validated" or len(data.get("D8_class_order",[]))!=30:
        raise ValueError("AH.7.20 artifact status or D8 dimension invalid")
    words=data["D8_class_order"];results={}
    for group in GROUPS:
        g=data["groups"][group];count=int(g["exact_class_count"]);raw_total=int(g["raw_decompositions_total"])
        if raw_total<=0: raise ValueError("empty group")
        hres={};hweight={};weighted_classes={}
        for h in HOLONOMIES:
            hs=g["holonomy_strata"][h];nh=int(hs["raw_decompositions"]);ph=nh/raw_total;hweight[h]=ph
            if len(hs["class_contributions"])!=count: raise ValueError("class count mismatch")
            marginal=vec30([x["KL_contribution_bits"] for x in hs["D8_contributions"]],f"{group}/{h}/marginal")
            vectors=[];crecords=[]
            for c in hs["class_contributions"]:
                v=vec30(c["contribution_by_D8_bits"],f"{group}/{h}/{c['profile_id']}")
                total=float(c["class_total_KL_bits"]);close(sum(v),total,"class vector sum")
                if total < -TOL: raise ValueError("negative class KL")
                sp=split_signed(v);close(sp["net_KL_bits"],total,"class P+N=L")
                rec={"profile_id":c["profile_id"],"exact_class_label":c["exact_class_label"],
                     "class_type":c["class_type"],"multiplicity":int(c["multiplicity"]),**sp,
                     "positive_D8_terms":[{"word":words[i],"index":i,"signed_term_bits":x} for i,x in enumerate(v) if x>0],
                     "negative_D8_terms":[{"word":words[i],"index":i,"signed_term_bits":x} for i,x in enumerate(v) if x<0]}
                crecords.append(rec);vectors.append(v)
                wc=weighted_classes.setdefault(c["profile_id"],{"profile_id":c["profile_id"],
                    "exact_class_label":c["exact_class_label"],"class_type":c["class_type"],
                    "multiplicity":int(c["multiplicity"]),"terms":[0.0]*30,
                    "positive_mass_bits":0.0,"negative_mass_bits":0.0})
                for i,x in enumerate(v): wc["terms"][i]+=ph*x
                wc["positive_mass_bits"]+=ph*sum(max(x,0.0) for x in v)
                wc["negative_mass_bits"]+=ph*sum(min(x,0.0) for x in v)
            wrecords=[]
            for i,word in enumerate(words):
                vals=[v[i] for v in vectors];close(sum(vals),marginal[i],f"class-to-word {group}/{h}/{word}")
                sp=split_signed(vals);close(sp["net_KL_bits"],marginal[i],"word P+N=L")
                wrecords.append({"word":word,"index":i,**sp,
                    "classes_positive":sum(x>0 for x in vals),"classes_negative":sum(x<0 for x in vals)})
            mi=float(hs["I_W_C_given_h_bits"])
            close(sum(marginal),mi,f"MI by words {group}/{h}")
            close(sum(float(c["class_total_KL_bits"]) for c in hs["class_contributions"]),mi,f"MI by classes {group}/{h}")
            hres[h]={"raw_decompositions":nh,"holonomy_weight":ph,"I_W_C_given_h_bits":mi,
                "positive_total_bits":sum(x["positive_sum_bits"] for x in crecords),
                "negative_total_bits":sum(x["negative_sum_bits"] for x in crecords),
                "net_total_bits":sum(x["net_KL_bits"] for x in crecords),
                "classes_with_cancellation":sum(x["negative_mass_abs_bits"]>0 for x in crecords),
                "classes":sorted(crecords,key=lambda x:(-x["negative_mass_abs_bits"],x["profile_id"])),
                "words":sorted(wrecords,key=lambda x:(-x["negative_mass_abs_bits"],x["index"]))}
        weighted_words=[];expected=[float(x["KL_contribution_bits"]) for x in g["weighted_D8_contributions"]]
        for i,word in enumerate(words):
            p=sum(hweight[h]*sum(max(float(c["contribution_by_D8_bits"][i]),0) for c in g["holonomy_strata"][h]["class_contributions"]) for h in HOLONOMIES)
            n=sum(hweight[h]*sum(min(float(c["contribution_by_D8_bits"][i]),0) for c in g["holonomy_strata"][h]["class_contributions"]) for h in HOLONOMIES)
            close(p+n,expected[i],f"weighted word reconciliation {group}/{word}")
            sp=split_signed([p,n]);weighted_words.append({"word":word,"index":i,**sp})
        weighted_class_rows=[]
        for wc in weighted_classes.values():
            v=wc["terms"];p=wc["positive_mass_bits"];n=wc["negative_mass_bits"]
            sp={"positive_sum_bits":p,"negative_sum_bits":n,"net_KL_bits":sum(v),
                "negative_mass_abs_bits":-n,"cancellation_fraction":(-n/p if p>0 else None)}
            close(sum(v),p+n,f"weighted class signed split {group}/{wc['profile_id']}")
            weighted_class_rows.append({k:wc[k] for k in ("profile_id","exact_class_label","class_type","multiplicity")} | sp |
                {"positive_net_D8_terms":[{"word":words[i],"index":i,"signed_term_bits":x} for i,x in enumerate(v) if x>0],
                 "negative_net_D8_terms":[{"word":words[i],"index":i,"signed_term_bits":x} for i,x in enumerate(v) if x<0]})
            close(sum(v),sum(hweight[h]*next(c["class_total_KL_bits"] for c in g["holonomy_strata"][h]["class_contributions"] if c["profile_id"]==wc["profile_id"]) for h in HOLONOMIES),"weighted class")
        total=float(g["I_W_C_given_H_bits"])
        close(sum(x["net_KL_bits"] for x in weighted_words),total,"weighted MI by words")
        close(sum(x["net_KL_bits"] for x in weighted_class_rows),total,"weighted MI by classes")
        rhos=sorted(x["cancellation_fraction"] for x in weighted_class_rows if x["cancellation_fraction"] is not None)
        def q(p):
            if not rhos:return None
            z=(len(rhos)-1)*p;lo=math.floor(z);hi=math.ceil(z)
            return rhos[lo] if lo==hi else rhos[lo]*(hi-z)+rhos[hi]*(z-lo)
        results[group]={"component_count":g["component_count"],"exact_class_count":count,
            "raw_decompositions_total":raw_total,"I_W_C_given_H_bits":total,"holonomy_weights":hweight,
            "holonomy_strata":hres,
            "weighted_signed_totals":{"positive_sum_bits":sum(x["positive_sum_bits"] for x in weighted_class_rows),
                "negative_sum_bits":sum(x["negative_sum_bits"] for x in weighted_class_rows),
                "net_KL_bits":sum(x["net_KL_bits"] for x in weighted_class_rows)},
            "weighted_classes_with_cancellation":sum(x["negative_mass_abs_bits"]>0 for x in weighted_class_rows),
            "weighted_class_rows":sorted(weighted_class_rows,key=lambda x:(-x["negative_mass_abs_bits"],x["profile_id"])),
            "weighted_word_rows":sorted(weighted_words,key=lambda x:(-x["negative_mass_abs_bits"],x["index"])),
            "cancellation_fraction_distribution":{"n_classes_with_positive_mass":len(rhos),
                "median":q(.5),"q25":q(.25),"q75":q(.75),"minimum":min(rhos) if rhos else None,"maximum":max(rhos) if rhos else None}}
    return {"status":"validated","stage":"AH.7.21","source":{"artifact_id":17052946470,"run_id":49914222969,"json_sha256":EXPECTED},
        "tolerance_bits":TOL,"D8_class_order":words,"groups":results,
        "interpretation_limit":"Finite empirical census and AH.7.20 algebraic representation only; no IID inference, significance, causality, or topological invariance."}
def main():
    p=argparse.ArgumentParser();p.add_argument("--ah720",type=Path,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    raw=a.ah720.read_bytes();digest=hashlib.sha256(raw).hexdigest()
    if digest!=EXPECTED: raise SystemExit(f"AH.7.20 SHA-256 mismatch: {digest}")
    result=audit(json.loads(raw));a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    for name,g in result["groups"].items():
        print(json.dumps({"group":name,"MI_bits":g["I_W_C_given_H_bits"],
            "classes_with_cancellation":g["weighted_classes_with_cancellation"],
            "top_classes":[{"profile_id":c["profile_id"],"negative_bits":c["negative_mass_abs_bits"],"rho":c["cancellation_fraction"]} for c in g["weighted_class_rows"][:4]],
            "top_words":[{"word":w["word"],"negative_bits":w["negative_mass_abs_bits"],"rho":w["cancellation_fraction"]} for w in g["weighted_word_rows"][:4]]},sort_keys=True))
if __name__=="__main__":main()
