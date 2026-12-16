#!/usr/bin/env python3
"""Exact-class by D8-word decomposition of conditional KL, AH.7.20."""
from __future__ import annotations
import argparse,hashlib,json,math
from pathlib import Path

EXPECTED={
 "ah71":"42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87",
 "ah78":"ca7eeb385eedfdb04e4104ced3f0a8a5678086348b8f8a80cada5ba12fee050b",
 "ah718":"840512bc5e79fc890e32fad98824cf0b88bf113e194addfd83cc25006edbd4f0",
 "ah719":"e8a6ee919a6bfa41c5ea337c1901a4f0f9a5667adbb2b01ff0488ee3a6c256ca",
}
GROUPS=("global","positive_local_MI_group","zero_local_MI_complement")
HOLONOMIES=("{1,4}","{2,3}")
D8_CLASSES=["00000000","00000001","00000011","00000101","00000111",
 "00001001","00001011","00001111","00010001","00010011","00010101",
 "00010111","00011011","00011111","00100101","00100111","00101011",
 "00101101","00101111","00110011","00110111","00111111","01010101",
 "01010111","01011011","01011111","01101111","01110111","01111111","11111111"]
TOL=1e-12

def load_json(path,key):
    raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
    if digest!=EXPECTED[key]:raise ValueError(f"SHA-256 mismatch {key}: {digest}")
    return json.loads(raw)

def close(a,b,label):
    if abs(float(a)-float(b))>TOL:raise ValueError(f"{label}: {a} != {b}")

def validate_vector(vector,label):
    if len(vector)!=30:raise ValueError(f"{label}: expected 30 D8 entries")
    vals=[float(x) for x in vector]
    if any(not math.isfinite(x) for x in vals):raise ValueError(f"{label}: nonfinite value")
    return vals

def analyze(ah71,ah78,ah718,ah719):
    if ah71.get("status")!="passed":raise ValueError("AH.7.1 status invalid")
    if ah78.get("status")!="validated" or ah718.get("status")!="validated" or ah719.get("status")!="validated":
        raise ValueError("reference artifact status invalid")
    if len(ah71.get("joint_global_30x2_decompositions",[]))!=30:raise ValueError("AH.7.1 must contain 30x2 census")
    groups_out={}
    for group in GROUPS:
        g=ah718["groups"][group];g78=ah78["groups"][group];g19=ah719["groups"][group]
        strata=g["holonomy_strata"]
        raw_total=int(g["raw_decompositions_total"])
        if not raw_total:raise ValueError("empty group raw total")
        class_count=len(strata[HOLONOMIES[0]]["class_contributions"])
        if class_count!=g["exact_class_count"]:raise ValueError("exact class count mismatch")
        h_results={};weighted_word=[0.0]*30;weighted_class_word={}
        for h in HOLONOMIES:
            hs=strata[h];raw_h=int(hs["raw_decompositions"])
            p_h=raw_h/raw_total
            words=validate_vector(hs["d8_contributions"],f"{group}/{h} aggregate D8")
            if len(hs["class_contributions"])!=class_count:raise ValueError("class universe differs by holonomy")
            h78=next((x for x in g78["holonomy_strata"] if x["holonomy"]==h),None)
            if h78 is None:raise ValueError(f"AH.7.8 missing stratum {group}/{h}")
            ref78={int(x["class_index"]):x for x in h78["d8_contributions"]}
            for i,word in enumerate(D8_CLASSES):
                x=ref78.get(i)
                ref=float(x["KL_contribution_bits"]) if x else 0.0
                close(words[i],ref,f"AH.7.8 D8 reconciliation {group}/{h}/{word}")
                if x and x["canonical_word"]!=word:raise ValueError("D8 canonical label/index mismatch")
            old_h19=g19["holonomy_strata"][h]
            old_by_profile={x["profile_id"]:x for x in old_h19["class_decompositions"]}
            class_records=[];word_from_classes=[0.0]*30
            for c in hs["class_contributions"]:
                profile=c["profile_id"]
                vec=validate_vector(c["class_total_KL_by_D8_bits"],f"{group}/{h}/{profile}")
                total=float(c["class_total_KL_bits"])
                close(sum(vec),total,f"class vector sum {group}/{h}/{profile}")
                old=old_by_profile.get(profile)
                if old is None:raise ValueError(f"AH.7.19 missing profile {profile}")
                close(total,old["class_total_KL_bits"],f"AH.7.19 class total {group}/{h}/{profile}")
                close(float(c["per_component_KL_bits"]),old["per_component_KL_bits"],f"per component {group}/{h}/{profile}")
                mult=int(c["multiplicity"])
                if mult!=int(old["multiplicity"]):raise ValueError("class multiplicity mismatch")
                for i,v in enumerate(vec):word_from_classes[i]+=v
                positive=sorted([{"class_index":i,"canonical_word":D8_CLASSES[i],
                    "signed_class_D8_term_bits":v,"per_component_signed_term_bits":v/mult}
                    for i,v in enumerate(vec) if v>0],
                    key=lambda x:(-x["signed_class_D8_term_bits"],x["class_index"]))
                negative=sorted([{"class_index":i,"canonical_word":D8_CLASSES[i],
                    "signed_class_D8_term_bits":v,"per_component_signed_term_bits":v/mult}
                    for i,v in enumerate(vec) if v<0],
                    key=lambda x:(x["signed_class_D8_term_bits"],x["class_index"]))
                class_records.append({"profile_id":profile,"exact_class_label":c["exact_class_label"],
                    "class_type":c["class_type"],"multiplicity":mult,
                    "class_total_KL_bits":total,"per_component_KL_bits":float(c["per_component_KL_bits"]),
                    "positive_D8_term_sum_bits":sum(positive_item["signed_class_D8_term_bits"] for positive_item in positive),
                    "negative_D8_term_sum_bits":sum(negative_item["signed_class_D8_term_bits"] for negative_item in negative),
                    "largest_positive_D8_terms":positive[:5],"largest_negative_D8_terms":negative[:5],
                    "contribution_by_D8_bits":vec})
                wk=weighted_class_word.setdefault(profile,{"profile_id":profile,
                    "exact_class_label":c["exact_class_label"],"class_type":c["class_type"],
                    "multiplicity":mult,"weighted_class_total_KL_bits":0.0,
                    "weighted_per_component_KL_bits":0.0,"weighted_contribution_by_D8_bits":[0.0]*30})
                wk["weighted_class_total_KL_bits"]+=p_h*total
                wk["weighted_per_component_KL_bits"]+=p_h*float(c["per_component_KL_bits"])
                for i,v in enumerate(vec):wk["weighted_contribution_by_D8_bits"][i]+=p_h*v
            for i in range(30):
                close(word_from_classes[i],words[i],f"class-to-word sum {group}/{h}/{D8_CLASSES[i]}")
                weighted_word[i]+=p_h*words[i]
            mi=float(hs["I_W_C_given_h_bits"])
            close(sum(words),mi,f"MI sum by D8 {group}/{h}")
            close(sum(word_from_classes),mi,f"MI sum by classes {group}/{h}")
            h_results[h]={"raw_decompositions":raw_h,"holonomy_weight_in_group":p_h,
                "I_W_C_given_h_bits":mi,"D8_contributions":[
                  {"class_index":i,"canonical_word":D8_CLASSES[i],"KL_contribution_bits":words[i],
                   "share_of_conditional_MI":(words[i]/mi if mi else None),
                   "classes_with_positive_contribution":sum(1 for c in hs["class_contributions"] if c["class_total_KL_by_D8_bits"][i]>0)}
                  for i in range(30)],
                "class_contributions":class_records,
                "top_D8_words":sorted([{"class_index":i,"canonical_word":D8_CLASSES[i],
                    "KL_contribution_bits":v,"share_of_conditional_MI":(v/mi if mi else None)}
                    for i,v in enumerate(words) if v>0],key=lambda x:(-x["KL_contribution_bits"],x["class_index"]))[:10]}
        weighted_total=float(g["I_W_C_given_H_bits"])
        close(sum(weighted_word),weighted_total,f"weighted global MI {group}")
        weighted_classes=list(weighted_class_word.values())
        for c in weighted_classes:
            vec=c["weighted_contribution_by_D8_bits"]
            close(sum(vec),c["weighted_class_total_KL_bits"],f"weighted class vector {group}/{c['profile_id']}")
            c["positive_D8_terms"]=sorted([{"class_index":i,"canonical_word":D8_CLASSES[i],
                "weighted_signed_term_bits":v,"weighted_per_component_signed_term_bits":v/c["multiplicity"]}
                for i,v in enumerate(vec) if v>0],key=lambda x:(-x["weighted_signed_term_bits"],x["class_index"]))[:5]
            c["negative_D8_terms"]=sorted([{"class_index":i,"canonical_word":D8_CLASSES[i],
                "weighted_signed_term_bits":v,"weighted_per_component_signed_term_bits":v/c["multiplicity"]}
                for i,v in enumerate(vec) if v<0],key=lambda x:(x["weighted_signed_term_bits"],x["class_index"]))[:5]
            c["positive_D8_term_sum_bits"]=sum(v for v in vec if v>0)
            c["negative_D8_term_sum_bits"]=sum(v for v in vec if v<0)
        close(sum(c["weighted_class_total_KL_bits"] for c in weighted_classes),weighted_total,f"weighted classes total {group}")
        # Independent census control: global raw D8 x holonomy totals equal AH.7.1.
        if group=="global":
            for i in range(30):
                for hi,h in enumerate(HOLONOMIES):
                    expected=int(ah71["joint_global_30x2_decompositions"][i][hi])
                    observed=next(x for x in h_results[h]["D8_contributions"] if x["class_index"]==i)
                    # raw decomposition counts are included in AH.7.8, not the KL record; use AH.7.8 directly.
                    refh=next(x for x in g78["holonomy_strata"] if x["holonomy"]==h)
                    refx=next((x for x in refh["d8_contributions"] if int(x["class_index"])==i),None)
                    actual=int(refx["raw_decompositions"]) if refx else 0
                    if actual!=expected:raise ValueError(f"AH.7.1 raw D8 census mismatch {h}/{i}: {actual} != {expected}")
        groups_out[group]={"component_count":g["component_count"],"exact_class_count":class_count,
            "raw_decompositions_total":raw_total,"I_W_C_given_H_bits":weighted_total,
            "holonomy_strata":h_results,
            "weighted_D8_contributions":[{"class_index":i,"canonical_word":D8_CLASSES[i],
                "KL_contribution_bits":weighted_word[i],"share_of_conditional_MI":weighted_word[i]/weighted_total,
                "classes_with_positive_contribution":sum(1 for c in weighted_classes if c["weighted_contribution_by_D8_bits"][i]>0)}
                for i in range(30)],
            "top_weighted_D8_words":sorted([{"class_index":i,"canonical_word":D8_CLASSES[i],
                "KL_contribution_bits":v,"share_of_conditional_MI":v/weighted_total}
                for i,v in enumerate(weighted_word) if v>0],key=lambda x:(-x["KL_contribution_bits"],x["class_index"]))[:10],
            "weighted_class_contributions":sorted(weighted_classes,key=lambda x:(-x["weighted_class_total_KL_bits"],x["profile_id"]))}
    return {"status":"validated","sources":{
      "AH.7.1":"run 49803451685 / artifact 17008002286 / JSON SHA-256 "+EXPECTED["ah71"],
      "AH.7.8":"run 49905354852 / artifact 17049086470 / JSON SHA-256 "+EXPECTED["ah78"],
      "AH.7.18":"run 49912713256 / artifact 17052996168 / JSON SHA-256 "+EXPECTED["ah718"],
      "AH.7.19":"run 49913330765 / artifact 17052701005 / JSON SHA-256 "+EXPECTED["ah719"]},
      "D8_class_order":D8_CLASSES,"tolerance_bits":TOL,"groups":groups_out,
      "interpretation_limit":"Exact algebraic decomposition of finite empirical census; no IID inference, significance, causality, or topological invariance."}

def main():
    p=argparse.ArgumentParser()
    for name in ("ah71","ah78","ah718","ah719"):p.add_argument("--"+name,type=Path,required=True)
    p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    result=analyze(*(load_json(getattr(a,n),n) for n in ("ah71","ah78","ah718","ah719")))
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"status":result["status"],"groups":{
      g:{"I_W_C_given_H_bits":v["I_W_C_given_H_bits"],"top_D8":v["top_weighted_D8_words"][:3]}
      for g,v in result["groups"].items()}},sort_keys=True))
if __name__=="__main__":main()
