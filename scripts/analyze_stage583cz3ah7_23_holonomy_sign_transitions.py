#!/usr/bin/env python3
"""AH.7.23: sign transitions in exact-class x D8 KL terms across holonomies."""
from __future__ import annotations
import argparse, hashlib, json, math
from collections import Counter
from pathlib import Path

EXPECTED_AH720="22458ed3535cfdacafb4f2dabbe6a54809a35896dd2c1eafd55b56cb95a36cd8"
HOLONOMIES=("{1,4}","{2,3}")
GROUPS=("global","positive_local_MI_group","zero_local_MI_complement")
EPS=1e-15
TOL=1e-12

def load_source(path):
    raw=path.read_bytes()
    digest=hashlib.sha256(raw).hexdigest()
    if digest!=EXPECTED_AH720:
        raise ValueError(f"AH.7.20 SHA-256 mismatch: {digest}")
    data=json.loads(raw)
    if data.get("status")!="validated":
        raise ValueError("AH.7.20 source status is not validated")
    if len(data.get("D8_class_order",[]))!=30:
        raise ValueError("AH.7.20 must contain 30 D8 words")
    return data,digest

def close(a,b,label):
    if abs(float(a)-float(b))>TOL:
        raise ValueError(f"{label}: {a} != {b}")

def sign(x):
    x=float(x)
    if abs(x)<=EPS:return "0"
    return "+" if x>0 else "-"

def inspect_group(group_name,group,words):
    strata=group["holonomy_strata"]
    if set(strata)!=set(HOLONOMIES):
        raise ValueError(f"{group_name}: unexpected holonomy strata")
    maps={}
    for h in HOLONOMIES:
        rows=strata[h]["class_contributions"]
        current={r["profile_id"]:r for r in rows}
        if len(current)!=len(rows):
            raise ValueError(f"{group_name}/{h}: duplicate class profile")
        if len(current)==0:
            raise ValueError(f"{group_name}/{h}: empty class partition")
        for pid,r in current.items():
            vec=r["contribution_by_D8_bits"]
            if len(vec)!=30 or any(not math.isfinite(float(v)) for v in vec):
                raise ValueError(f"{group_name}/{h}/{pid}: invalid D8 vector")
            close(sum(map(float,vec)),r["class_total_KL_bits"],f"class sum {group_name}/{h}/{pid}")
        close(sum(r["class_total_KL_bits"] for r in rows),
              strata[h]["I_W_C_given_h_bits"],f"MI class sum {group_name}/{h}")
        maps[h]=current
    if set(maps[HOLONOMIES[0]])!=set(maps[HOLONOMIES[1]]):
        raise ValueError(f"{group_name}: class profiles differ between holonomies")

    counts=Counter()
    per_class=[]
    reversals=[]
    transition_classes=Counter()
    for pid in sorted(maps[HOLONOMIES[0]]):
        a=maps[HOLONOMIES[0]][pid];b=maps[HOLONOMIES[1]][pid]
        if (a["exact_class_label"],a["class_type"],a["multiplicity"]) != (b["exact_class_label"],b["class_type"],b["multiplicity"]):
            raise ValueError(f"{group_name}/{pid}: class metadata differs between holonomies")
        local=Counter();flips=[]
        for i,(x,y) in enumerate(zip(a["contribution_by_D8_bits"],b["contribution_by_D8_bits"])):
            sx,sy=sign(x),sign(y);key=f"{sx}>{sy}"
            counts[key]+=1;local[key]+=1
            if sx in ("+","-") and sy in ("+","-") and sx!=sy:
                item={"profile_id":pid,"exact_class_label":a["exact_class_label"],
                      "class_type":a["class_type"],"multiplicity":int(a["multiplicity"]),
                      "word_index":i,"word":words[i],"sign_transition":key,
                      "H_1_4_bits":float(x),"H_2_3_bits":float(y),
                      "absolute_change_bits":abs(float(y)-float(x))}
                reversals.append(item);flips.append(item)
        for k in local:
            if local[k]:transition_classes[k]+=1
        per_class.append({"profile_id":pid,"exact_class_label":a["exact_class_label"],
            "class_type":a["class_type"],"multiplicity":int(a["multiplicity"]),
            "transition_counts":dict(sorted(local.items())),
            "sign_reversal_count":len(flips),"sign_reversals":flips,
            "H_1_4_class_KL_bits":float(a["class_total_KL_bits"]),
            "H_2_3_class_KL_bits":float(b["class_total_KL_bits"])})
    nonzero=[abs(float(v)) for h in HOLONOMIES for r in maps[h].values()
             for v in r["contribution_by_D8_bits"] if sign(v)!="0"]
    return {"class_count":len(per_class),"class_word_cells":len(per_class)*30,
        "transition_counts":dict(sorted(counts.items())),
        "transition_class_incidence_counts":dict(sorted(transition_classes.items())),
        "sign_reversal_count":sum(v for k,v in counts.items() if k in ("+>-","->+")),
        "positive_to_negative_count":counts["+>-"],
        "negative_to_positive_count":counts["->+"],
        "classes_with_sign_reversal":sum(x["sign_reversal_count"]>0 for x in per_class),
        "minimum_nonzero_absolute_term_bits":min(nonzero) if nonzero else None,
        "sign_epsilon_bits":EPS,"reversals":reversals,
        "classes":per_class,
        "P25_diagnostic":next((x for x in per_class if x["profile_id"]=="P25"),None)}

def analyze(data,digest):
    words=data["D8_class_order"]
    groups={name:inspect_group(name,data["groups"][name],words) for name in GROUPS}
    g=groups["global"]
    reversals=g["reversals"]
    reversal_profiles=sorted({x["profile_id"] for x in reversals})
    p25=g["P25_diagnostic"]
    if len(reversals)!=4 or reversal_profiles!=["P04","P13","P20"]:
        raise ValueError("Unexpected global sign-reversal pattern; inspect source and tolerance")
    if p25 is None or p25["sign_reversal_count"]!=0:
        raise ValueError("P25 should not have a nonzero-to-nonzero sign reversal")
    if g["transition_counts"].get("->0")!=4 or p25["transition_counts"].get("->0")!=1:
        raise ValueError("Unexpected negative-to-zero transition pattern")
    return {"status":"validated","stage":"AH.7.23",
        "source":{"AH.7.20_run":"49914222969","AH.7.20_artifact":"17052946470",
          "AH.7.20_JSON_SHA256":digest},
        "D8_class_order":words,"holonomy_order":list(HOLONOMIES),
        "groups":groups,
        "global_summary":{"class_word_cells":g["class_word_cells"],
          "stable_positive":g["transition_counts"].get("+>+",0),
          "stable_negative":g["transition_counts"].get("->-",0),
          "stable_zero":g["transition_counts"].get("0>0",0),
          "positive_to_zero":g["transition_counts"].get("+>0",0),
          "negative_to_zero":g["transition_counts"].get("->0",0),
          "positive_to_negative":g["positive_to_negative_count"],
          "negative_to_positive":g["negative_to_positive_count"],
          "sign_reversals_total":g["sign_reversal_count"],
          "classes_with_sign_reversal":g["classes_with_sign_reversal"],
          "reversal_profiles":reversal_profiles,
          "P25_transition_counts":p25["transition_counts"]},
        "interpretation_limit":"Exact comparison of finite empirical class-by-D8 KL decompositions across two holonomy strata. The global and positive-local-MI groups are nested, not independent samples; sign changes are descriptive algebraic facts and do not establish causality, topological invariance, or universal behavior."}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--ah720",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    data,digest=load_source(a.ah720)
    result=analyze(data,digest)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result["global_summary"],sort_keys=True))
if __name__=="__main__":main()

# AH.7.23 CI trigger: exact source-backed comparison.

# CI rerun after artifact-token correction.
