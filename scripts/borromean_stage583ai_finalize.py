import json,re
from pathlib import Path
lines=Path("stage583ai_filter_benchmark.txt").read_text().splitlines()
m=re.fullmatch(r"META C=(\d+) D2=(\d+) sampled_p=(\d+) r_per_p=(\d+) targets=(\d+) filter=(.+)",lines[0]);assert m,lines[0]
c,d,s,r,n=map(int,m.groups()[:5]);assert (c,d,s,r,n)==(1123,1258837,32,1258837,3)
pat=re.compile(r"TARGET (\d+) checks=(\d+) short_complements=(\d+) safe_filter_kept=(\d+) false_negatives=(\d+) empty_rprime_pairs=(\d+) seconds=([0-9.eE+-]+)")
rows=[]
for line in lines[1:]:
 x=pat.fullmatch(line);assert x,line
 t,ch,short,kept,fn,empty=map(int,x.groups()[:6]);sec=float(x.group(7))
 assert t==len(rows) and ch==s*d and 0<=short<=ch and 0<=kept<=ch and fn==0 and 0<=empty<=ch and sec>0
 rows.append({"target":t,"sampled_pairs":ch,"short_complements":short,"safe_filter_candidates":kept,"false_negatives":fn,"fully_cancelled_r_pairs":empty,"elapsed_seconds":sec})
assert len(rows)==3
out={"stage":"583-AI","status":"refined_safe_length_filter_benchmark","domain":{"C_size":c,"D2_size":d,"target_length":26,"maximum_D2_word_length":32},"filter":{"derivation":"Write red(p r)=p' r' after maximal boundary cancellation. Then inverse(red(p r))=(r')^-1 (p')^-1. Let h=LCP((r')^-1,w), capped at |r'|. If h<|r'|, the first mismatch occurs inside (r')^-1, so the full LCP m equals h. If h=|r'|, the match may continue into (p')^-1, so m<=h+|p'|. Necessary for |q|<=32: if h<|r'| then h>=max(0,ceil((|s|+|w|-32)/2)); otherwise h+|p'| must meet that threshold.","scope":"algebraically necessary filter; sampled execution only measures selectivity and checks no false negatives in sample"},"sampling":{"method":"32 evenly spaced p words; all D2 r words per p and per target","pairs_per_target":s*d},"results":rows,"summary":{"false_negatives_in_sample":sum(x["false_negatives"] for x in rows),"exact_six_cell_membership_decided":False},"limitations":["No six-cell membership conclusion is drawn from the sample.","The filter is a necessary condition, not a complete index or exact search.","A complete join must still enumerate every candidate passing the condition, including fully cancelled r' cases."]}
Path("certificados").mkdir(exist_ok=True)
Path("certificados/borromean_stage583ai_refined_filter_benchmark.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({"filter":out["filter"],"results":rows,"summary":out["summary"]},indent=2))
