#!/usr/bin/env python3
import json,re
from pathlib import Path
s=Path("stage583ad_domain_audit.txt").read_text().splitlines()
m=re.fullmatch(r"META C2=(\d+) C3=(\d+) C2_nonidentity=(\d+) C3_nonidentity=(\d+) C2_subset_C3=(\d+) max_C2=(\d+) max_C3=(\d+)",s[0]);assert m,s[0]
c2,c3,n2,n3,subset,m2,m3=map(int,m.groups())
assert (c2,c3,n2,n3,subset,m2,m3)==(223,1123,222,1122,1,14,16)
h=re.fullmatch(r"WITNESS cells=6 reduced_length=(\d+) words=(\d+)",s[1]);assert h,s[1]
length,count=map(int,h.groups());assert count==6 and length>64
words=[]
for line in s[2:8]:
 p=list(map(int,line.split()));assert p[0]==len(p)-1
 w=p[1:];assert len(w)==14;words.append(w)
p=s[8].split();assert p[0]=="JOINED";assert int(p[1])==len(p)-2
joined=list(map(int,p[2:]));assert len(joined)==length
def reduce_cat(a,b):
 z=a[:]
 for x in b:
  if z and z[-1]==-x:z.pop()
  else:z.append(x)
 return z
z=[]
for w in words:z=reduce_cat(z,w)
assert z==joined
for a,b in zip(words,words[1:]):assert a[-1]!=-b[0]
out={"stage":"583-AD","status":"completed_exact_domain_audit",
"sets":{"C2_including_identity":c2,"C2_oriented_cells":n2,"C3_including_identity":c3,"C3_oriented_cells":n3,"C2_subset_C3":True,"max_C2_cell_length":m2,"max_C3_cell_length":m3},
"witness":{"factorization":"six C2 cells","cell_words":words,"reduced_word":joined,"reduced_length":length,"proof_not_in_C3_four_cells":"Every C3 cell has length at most 16, so any product of four has reduced length at most 64; this witness has reduced length >64."},
"conclusion":"The Stage 583-Y six-cell/radius-two domain is not contained in the Stage 583-AC four-cell/radius-three domain. The two negative search results cannot be combined as a monotone enlargement.",
"limitations":["This audit compares search domains; it does not decide any of the 45 target memberships in C3^5 or C3^6.","No reverse containment is asserted.","No conclusion about the full normal closure, peripheral preservation, or geometric realization follows."]}
Path("certificados").mkdir(exist_ok=True)
Path("certificados/borromean_stage583ad_domain_comparison.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({"C2":c2,"C3":c3,"witness_reduced_length":length,"not_in_C3_four_cells":True},indent=2))
