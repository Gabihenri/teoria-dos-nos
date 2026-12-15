#!/usr/bin/env python3
"""Prepare and reconcile Stage 583-Y: complete the third relator image for 45 maps."""
import json, hashlib, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
S582=Path("stage582_artifact/borromean_stage582_s4_conjugated_candidate_filter.json")
SF=Path("stage583f_artifact/borromean_stage583f_s5_finite_quotient_obstruction.json")
SA=Path("stage583a_artifact/borromean_stage583a_stallings_basis_audit.json")
SD=Path("stage583d_artifact/borromean_stage583d_four_cell_van_kampen_audit.json")
IN=Path("stage583y_candidates.txt"); OUTTXT=Path("stage583y_cpp_results.txt")
OUT=ROOT/"certificados/borromean_stage583y_third_relator_six_cell_audit.json"
def red(w):
 o=[]
 for x in w:
  if o and o[-1]==-x:o.pop()
  else:o.append(x)
 return tuple(o)
def inv(w):return tuple(-x for x in reversed(w))
def mul(a,b):return red((*a,*b))
def load(p):return json.loads(p.read_text())
def prepare():
 s582,sf,sa,sd=map(load,(S582,SF,SA,SD))
 assert s582["stage"]==582 and sf["stage"]=="583-F" and sa["stage"]=="583-A" and sd["stage"]=="583-D"
 rec=[]
 with IN.open("w") as f:
  f.write("684\n")
  for k,part in enumerate(s582["per_sign_pattern"]):
   signs=tuple(part["signs"]); ws=part["survivor_generator_conjugators"]
   surv=set(sf["per_sign_pattern"][k]["survivor_candidate_indices_in_stage582"])
   sep={w["candidate_index_in_stage582"] for w in sf["separation_witnesses"] if w["sign_pattern_index"]==k}
   autos=set(sa["per_sign_pattern"][k]["automorphism_candidate_indices"])
   assert len(surv)==204 and len(sep)==24
   for idx in sorted(surv|sep):
    images={i:mul(mul(tuple(ws[idx][i-1]),(signs[i-1]*(i%3+1),)),inv(tuple(ws[idx][i-1]))) for i in (1,2,3)}
    is_s=idx in surv; is_a=idx in autos
    rec.append({"pattern_index":k,"candidate_index_in_stage582":idx,"s5_survivor":is_s,"free_group_automorphism":is_a})
    f.write(f"{k} {idx} {int(is_s)} {int(is_a)} {' '.join(map(str,signs))}\n")
    for i in (1,2,3):
     w=images[i];f.write(str(len(w))+" "+" ".join(map(str,w))+"\n")
 assert len(rec)==684 and sum(x["s5_survivor"] for x in rec)==612
 print(json.dumps({"prepared":684,"S5_survivors":612,"source_artifacts_loaded":4}))
def finalize():
 s582,sf,sa,sd=map(load,(S582,SF,SA,SD))
 lines=OUTTXT.read_text().splitlines()
 assert lines[0]=="META D2=49279 D3=10889335 cells=222",lines[:1]
 assert len(lines)==685,len(lines)
 pat=re.compile(r"(\d+) pattern=(\d+) idx=(\d+) survivor=(\d+) auto=(\d+) len=(\d+),(\d+),(\d+) mask4=([01]{3}) tested=(\d+) missing=(-?\d+) p5=([01]) p6=([01])")
 rows=[]
 for line in lines[1:]:
  m=pat.fullmatch(line);assert m,line
  order,k,idx,surv,auto,l1,l2,l3=map(int,m.groups()[:8])
  mask=m.group(9);tested=int(m.group(10));missing=int(m.group(11));p5=int(m.group(12));p6=int(m.group(13))
  rows.append({"order":order,"pattern_index":k,"candidate_index_in_stage582":idx,"s5_survivor":bool(surv),
    "free_group_automorphism":bool(auto),"mapped_relator_lengths":[l1,l2,l3],"mask_through_four_cells":mask,
    "third_relator_tested":bool(tested),"missing_relator_index":missing if tested else None,
    "filling_through_five_cells":bool(p5) if tested else None,"filling_through_six_cells":bool(p6) if tested else None})
 selected=[r for r in rows if r["third_relator_tested"]]
 assert len(rows)==684 and len(selected)==45,len(selected)
 assert all(r["s5_survivor"] and r["free_group_automorphism"] and r["mask_through_four_cells"].count("1")==2 for r in selected)
 assert all(r["missing_relator_index"] in (1,2,3) for r in selected)
 bypat=[]
 for k in range(3):
  q=[r for r in selected if r["pattern_index"]==k]
  assert len(q)==15
  bypat.append({"pattern_index":k,"candidates_tested":15,
   "fills_through_five_cells":sum(r["filling_through_five_cells"] for r in q),
   "fills_through_six_cells":sum(r["filling_through_six_cells"] for r in q),
   "still_unfilled_through_six_cells":sum(not r["filling_through_six_cells"] for r in q)})
 assert all(r["filling_through_five_cells"]<=r["filling_through_six_cells"] for r in selected)
 summary={"S5_survivors":612,"S5_survivor_F3_automorphisms":594,
  "maps_with_exactly_two_relator_images_filled_through_four_cells":45,
  "third_relator_images_tested":45,
  "third_images_filled_through_five_cells":sum(r["filling_through_five_cells"] for r in selected),
  "third_images_filled_through_six_cells":sum(r["filling_through_six_cells"] for r in selected),
  "maps_with_all_three_relator_images_filled_by_six_cells":sum(r["filling_through_six_cells"] for r in selected),
  "full_normal_closure_membership_decided":False}
 payload={"stage":"583-Y","status":"completed_bounded_third_relator_search",
  "method":{"first_two_relator_images":"Reused exact Stage 583-D four-cell membership masks.",
   "third_relator_image":"For each of the 45 automorphisms with exactly two positive four-cell fillings, test the unique missing image in D2*D3 (up to five cells) and D3*D3 (up to six cells).",
   "cell_conjugator_radius":2,"dictionary_sizes":{"oriented_cells":222,"D2":49279,"D3":10889335}},
  "summary":summary,"per_sign_pattern":bypat,"candidate_results":selected,
  "source_sha256":{"stage582":hashlib.sha256(S582.read_bytes()).hexdigest(),
   "stage583a":hashlib.sha256(SA.read_bytes()).hexdigest(),"stage583d":hashlib.sha256(SD.read_bytes()).hexdigest(),
   "stage583f":hashlib.sha256(SF.read_bytes()).hexdigest()},
  "limitations":["The search is finite: conjugators of cells have reduced length at most two and the number of cells is at most six.",
   "A positive filling is an explicit product of allowed conjugate relator cells only if the enumerated factorization is retained; this certificate records membership flags, not full factorization words.",
   "Failure through six cells does not prove non-membership in the full normal closure.",
   "Only the 45 candidates with exactly two four-cell fillings were extended; the other 549 automorphism survivors were not extended.",
   "This is a test of relator images, not a complete proof of peripheral preservation or geometric realization."],
  "reproducibility":{"python":"scripts/borromean_stage583y_prepare_finalize.py",
   "cpp":"scripts/borromean_stage583y_third_relator.cpp","workflow":".github/workflows/borromean-stage583y-third-relator.yml"}}
 OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
 print(json.dumps({"summary":summary,"per_sign_pattern":bypat},indent=2))
if __name__=="__main__":
 import sys
 assert len(sys.argv)==2 and sys.argv[1] in ("prepare","finalize")
 prepare() if sys.argv[1]=="prepare" else finalize()
