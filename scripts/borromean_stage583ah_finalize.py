import json,re
from pathlib import Path
lines=Path("stage583ah_filter_benchmark.txt").read_text().splitlines()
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
out={"stage":"583-AH","status":"safe_length_filter_benchmark","domain":{"C_size":c,"D2_size":d,"target_length":26,"maximum_D2_word_length":32},"filter":{"derivation":"For s=red(p r), q=red(s^-1 w), |q|=|s|+|w|-2m where m=LCP(s^-1,w). If r loses l initial letters in boundary cancellation, then s^-1 begins with inverse(r[l:]) followed by inverse(p_without_last_l). Thus m cannot exceed h+|p_without_last_l|, where h=LCP(inverse(r[l:]),w). Necessary condition for |q|<=32: h+|p_remaining| >= max(0,ceil((|s|+|w|-32)/2)).","scope":"necessary condition only; it is not by itself an index or complete six-cell search"},"sampling":{"method":"32 evenly spaced p words; all D2 r words per p and per target","pairs_per_target":s*d},"results":rows,"summary":{"false_negatives_in_sample":sum(x["false_negatives"] for x in rows),"exact_six_cell_membership_decided":False},"limitations":["The filter is checked only on the deterministic sample, not proven by empirical testing; its algebraic necessity follows from the stated length and LCP identity.","No sampled result decides membership in C^6.","A full exact join still needs an index that enumerates every pair satisfying the necessary condition, including complete boundary cancellation."]}
Path("certificados").mkdir(exist_ok=True)
Path("certificados/borromean_stage583ah_safe_filter_benchmark.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
