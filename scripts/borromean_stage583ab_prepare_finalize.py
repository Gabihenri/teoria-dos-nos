#!/usr/bin/env python3
"""Prepare and certify the exact 45 Stage-583-Y missing relator images in C^3."""
import hashlib, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
S582=Path("stage582_artifact/borromean_stage582_s4_conjugated_candidate_filter.json")
SA=Path("stage583a_artifact/borromean_stage583a_stallings_basis_audit.json")
SD=Path("stage583d_artifact/borromean_stage583d_four_cell_van_kampen_audit.json")
SF=Path("stage583f_artifact/borromean_stage583f_s5_finite_quotient_obstruction.json")
SY=Path("stage583y_artifact/borromean_stage583y_third_relator_six_cell_audit.json")
INPUT=Path("stage583ab_targets.txt")
RESULTS=Path("stage583ab_cpp_results.txt")
OUT=ROOT/"certificados/borromean_stage583ab_directed_vankampen_radius3.json"
RELATORS=[
 (2,-3,-2,3,1,-3,2,3,-2,-1),
 (3,-1,-3,1,2,-1,3,1,-3,-2),
 (1,-2,-1,2,3,-2,1,2,-1,-3),
]
def load(p): return json.loads(p.read_text())
def red(*parts):
 out=[]
 for part in parts:
  for x in part:
   if out and out[-1]==-x: out.pop()
   else: out.append(x)
 return tuple(out)
def inv(w): return tuple(-x for x in reversed(w))
def prepare():
 s582,sa,sd,sf,sy=map(load,(S582,SA,SD,SF,SY))
 assert s582["stage"]==582 and sa["stage"]=="583-A" and sd["stage"]=="583-D" and sf["stage"]=="583-F" and sy["stage"]=="583-Y"
 rows={(x["pattern_index"],x["candidate_index_in_stage582"]):x for x in sy["candidate_results"]}
 assert len(rows)==45
 survivor_sets=[set(x["survivor_candidate_indices_in_stage582"]) for x in sf["per_sign_pattern"]]
 automorphism_sets=[set(x["automorphism_candidate_indices"]) for x in sa["per_sign_pattern"]]
 targets=[]
 with INPUT.open("w") as f:
  f.write(f"{len(rows)}\n")
  for (k,idx),audit in sorted(rows.items()):
   part=s582["per_sign_pattern"][k]; signs=tuple(part["signs"]); conjugators=part["survivor_generator_conjugators"]
   assert audit["s5_survivor"] and audit["free_group_automorphism"] and idx in survivor_sets[k] and idx in automorphism_sets[k]
   images=[red(conjugators[idx][i-1],(signs[i-1]*(i%3+1),),inv(conjugators[idx][i-1])) for i in (1,2,3)]
   mapped=[]
   for rel in RELATORS:
    word=()
    for x in rel: word=red(word,images[x-1] if x>0 else inv(images[-x-1]))
    mapped.append(word)
   assert [len(w) for w in mapped]==audit["mapped_relator_lengths"],(k,idx)
   mask=audit["mask_through_four_cells"]; missing=audit["missing_relator_index"]-1
   assert mask.count("0")==1 and mask.index("0")==missing
   target=mapped[missing]
   targets.append({"pattern_index":k,"candidate_index_in_stage582":idx,
    "missing_relator_index":missing+1,"mask_through_four_cells":mask,
    "target_word":list(target),"target_length":len(target)})
   f.write(f"{k} {idx} {missing+1} {len(target)} "+" ".join(map(str,target))+"\n")
 assert len(targets)==45 and [sum(t["pattern_index"]==k for t in targets) for k in range(3)]==[15,15,15]
 payload={"stage":"583-AB","targets":targets,"source_sha256":{
  "stage582":hashlib.sha256(S582.read_bytes()).hexdigest(),
  "stage583a":hashlib.sha256(SA.read_bytes()).hexdigest(),
  "stage583d":hashlib.sha256(SD.read_bytes()).hexdigest(),
  "stage583f":hashlib.sha256(SF.read_bytes()).hexdigest(),
  "stage583y":hashlib.sha256(SY.read_bytes()).hexdigest()}}
 payload["targets_input_sha256"]=hashlib.sha256(INPUT.read_bytes()).hexdigest()
 Path("stage583ab_source_manifest.json").write_text(json.dumps(payload,indent=2)+"\n")
 print(json.dumps({"prepared_targets":len(targets),"per_pattern":[15,15,15],
  "target_length_min":min(t["target_length"] for t in targets),
  "target_length_max":max(t["target_length"] for t in targets)}))
def finalize():
 manifest=load(Path("stage583ab_source_manifest.json"))
 lines=RESULTS.read_text().splitlines()
 assert len(lines)>=2 and lines[0]=="META cells=1123 max_cell_length=16" and lines[1]=="SELFTEST positive_witnesses=31 negative_length_bound=PASS",lines[:2]
 assert hashlib.sha256(INPUT.read_bytes()).hexdigest()==manifest["targets_input_sha256"]
 pat=re.compile(r"TARGET (\d+) pattern=(\d+) candidate=(\d+) missing_relator=(\d+) result=([01])(.*)")
 results=[]
 for line in lines[2:]:
  m=pat.fullmatch(line); assert m,line
  order,k,idx,missing,yes=map(int,m.groups()[:5]); tail=m.group(6).split()
  row={"order":order,"pattern_index":k,"candidate_index_in_stage582":idx,
       "missing_relator_index":missing,"found_in_C3":bool(yes),
       "target_word":manifest["targets"][order]["target_word"]}
  if yes:
   pos=0; words=[]
   for _ in range(3):
    n=int(tail[pos]);pos+=1;w=list(map(int,tail[pos:pos+n]));pos+=n;words.append(w)
   assert pos==len(tail)
   row["witness_cells"]=words
   assert len(words)==3 and all(len(w)<=16 for w in words)
   row["witness_product_length_upper_bound"]=sum(map(len,words))
  else: assert not tail
  results.append(row)
 assert len(results)==45
 assert [(r["pattern_index"],r["candidate_index_in_stage582"]) for r in results]==[
  (t["pattern_index"],t["candidate_index_in_stage582"]) for t in manifest["targets"]]
 assert all(not r["found_in_C3"] for r in results)
 by=[]
 for k in range(3):
  q=[r for r in results if r["pattern_index"]==k]
  by.append({"pattern_index":k,"tested":len(q),"found":sum(r["found_in_C3"] for r in q),"not_found":sum(not r["found_in_C3"] for r in q)})
 payload={"stage":"583-AB","status":"completed_exact_bounded_search",
  "method":{"set":"C consists of the identity and all distinct oriented relator cells with reduced conjugator length at most 3.",
   "membership":"For each (a,b) in C^2, test c=red((ab)^-1 w) for exact membership in C.",
   "factorization":"w=a*b*c; at most three cells, each conjugator radius <=3.",
   "cell_set_size_including_identity":1123,"oriented_cells_before_identity":1122,
   "max_cell_word_length":16,"raw_pair_checks_upper_bound_per_target":1123**2},
  "summary":{"targets_tested":45,"positive_C3_fillings":sum(r["found_in_C3"] for r in results),
   "negative_C3_searches":sum(not r["found_in_C3"] for r in results),
   "full_normal_closure_membership_decided":False},
  "per_sign_pattern":by,"candidate_results":results,
  "source_sha256":manifest["source_sha256"],"targets_input_sha256":manifest["targets_input_sha256"],
  "limitations":[
   "The search tests only products of at most three cells whose conjugators have reduced length at most 3.",
   "A negative result does not prove non-membership in the full normal closure; more cells or larger conjugators may be required.",
   "The 45 targets are the unique missing relator images from the Stage 583-Y bounded four-cell masks; this does not extend the Stage 583-Y six-cell search in a monotone way because the allowed cell-conjugator radius and number of factors differ.",
   "No conclusion about peripheral preservation, geometric realization, or existence of a Borromean-complement homeomorphism follows from this finite search."
  ],
  "reproducibility":{"python":"scripts/borromean_stage583ab_prepare_finalize.py",
   "cpp":"scripts/borromean_stage583ab_directed_vankampen.cpp",
   "workflow":".github/workflows/borromean-stage583ab-directed-vankampen.yml"}}
 OUT.parent.mkdir(parents=True,exist_ok=True);OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
 print(json.dumps({"summary":payload["summary"],"per_sign_pattern":by},indent=2))
if __name__=="__main__":
 import sys
 assert len(sys.argv)==2 and sys.argv[1] in ("prepare","finalize")
 prepare() if sys.argv[1]=="prepare" else finalize()
