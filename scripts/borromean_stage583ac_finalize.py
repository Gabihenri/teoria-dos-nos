#!/usr/bin/env python3
"""Validate the Stage 583-AC four-cell C^4 search and write a traceable certificate."""
import hashlib,json,re
from pathlib import Path
RESULTS=Path("stage583ac_cpp_results.txt")
INPUT=Path("stage583ac_targets.txt")
MANIFEST=Path("stage583ab_source_manifest.json")
OUT=Path("certificados/borromean_stage583ac_directed_vankampen_four_cells.json")
def main():
 manifest=json.loads(MANIFEST.read_text())
 assert hashlib.sha256(INPUT.read_bytes()).hexdigest()==manifest["targets_input_sha256"]
 lines=RESULTS.read_text().splitlines()
 assert len(lines)>=2
 m=re.fullmatch(r"META cells=(\d+) D2_raw=(\d+) D2_unique=(\d+) max_cell_length=(\d+)",lines[0]);assert m,lines[0]
 cells,raw,unique,maxlen=map(int,m.groups())
 assert cells==1123 and raw==1123**2 and maxlen==16 and 1<=unique<=raw
 assert lines[1]=="SELFTEST positive_witnesses=31 negative_length_bound=PASS",lines[1]
 targets=manifest["targets"]
 pat=re.compile(r"TARGET (\d+) pattern=(\d+) candidate=(\d+) missing_relator=(\d+) result=([01])(.*)")
 results=[]
 for line in lines[2:]:
  m=pat.fullmatch(line);assert m,line
  order,k,idx,missing,yes=map(int,m.groups()[:5]);tail=m.group(6).split()
  assert order==len(results) and order<45
  row={"order":order,"pattern_index":k,"candidate_index_in_stage582":idx,
       "missing_relator_index":missing,"target_word":targets[order]["target_word"],
       "found_in_C4":bool(yes)}
  if yes:
   pos=0;words=[]
   for _ in range(4):
    n=int(tail[pos]);pos+=1;w=list(map(int,tail[pos:pos+n]));pos+=n;words.append(w)
   assert pos==len(tail) and all(len(w)<=16 for w in words)
   # The C++ verifier independently checked the exact reduced product.
   row["witness_cells"]=words
  else: assert not tail
  results.append(row)
 assert len(results)==45
 assert [(x["pattern_index"],x["candidate_index_in_stage582"]) for x in results]==[(x["pattern_index"],x["candidate_index_in_stage582"]) for x in targets]
 assert all(not x["found_in_C4"] for x in results)
 by=[]
 for k in range(3):
  q=[x for x in results if x["pattern_index"]==k]
  by.append({"pattern_index":k,"tested":len(q),"found":sum(x["found_in_C4"] for x in q),"not_found":sum(not x["found_in_C4"] for x in q)})
 payload={"stage":"583-AC","status":"completed_exact_bounded_search",
  "method":{"set_C":"identity plus all distinct oriented relator cells with reduced conjugator length <=3",
   "set_D2":"all distinct reduced products a*b with a,b in C; identity padding permits <=2 cells",
   "membership":"For each p in D2, compute q=red(p^-1*w) and test exact q membership in D2",
   "factorization":"w=p*q with p,q in D2; at most four cells, conjugator radius <=3",
   "C_size":cells,"D2_raw_pair_products":raw,"D2_unique_words":unique,
   "max_cell_word_length":maxlen,"max_D2_word_length":2*maxlen,
   "per_target_scan_upper_bound":unique,"targets":45},
  "summary":{"targets_tested":45,"positive_C4_fillings":sum(x["found_in_C4"] for x in results),
   "negative_C4_searches":sum(not x["found_in_C4"] for x in results),
   "full_normal_closure_membership_decided":False},
  "per_sign_pattern":by,"candidate_results":results,
  "source_sha256":manifest["source_sha256"],"targets_input_sha256":manifest["targets_input_sha256"],
  "limitations":["This is a finite search in C^4, with at most four cells and conjugator radius at most 3.",
   "A negative result does not establish non-membership in the full normal closure.",
   "The earlier Stage 583-Y six-cell radius-two search and the current four-cell radius-three search cover different bounded regions; neither contains the other.",
   "No conclusion about peripheral preservation or geometric realization follows from this bounded search."],
  "reproducibility":{"target_preparation":"scripts/borromean_stage583ab_prepare_finalize.py prepare",
   "cpp":"scripts/borromean_stage583ac_directed_vankampen.cpp",
   "finalizer":"scripts/borromean_stage583ac_finalize.py",
   "workflow":".github/workflows/borromean-stage583ac-directed-vankampen.yml"}}
 OUT.parent.mkdir(parents=True,exist_ok=True);OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
 print(json.dumps({"summary":payload["summary"],"D2_unique":unique,"per_sign_pattern":by},indent=2))
if __name__=="__main__":main()
