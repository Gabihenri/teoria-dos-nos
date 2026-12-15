#!/usr/bin/env python3
"""Stage 439: replay Tietze substitutions on all based peripheral words."""
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def inv(w): return [(g,-s) for g,s in reversed(w)]
def red(w):
 o=[]
 for g,s in w:
  if o and o[-1][0]==g and o[-1][1]==-s:o.pop()
  else:o.append((g,s))
 return o
def sub(w,g,e):
 ie=inv(e);o=[]
 for h,s in w:o.extend((e if s==1 else ie) if h==g else [(h,s)])
 return red(o)
def cyclic(w):
 w=red(w)
 while len(w)>1 and w[0][0]==w[-1][0] and w[0][1]==-w[-1][1]:w=red(w[1:-1])
 return w
def mapped(w,m):
 o=[]
 for g,s in w:
  e=[(a,int(b)) for a,b in m[g]]
  o.extend(e if s==1 else inv(e))
 return red(o)
def conjugator(x,y):
 x=cyclic(x);y=cyclic(y)
 if len(x)!=len(y):return None
 if not x:return []
 for k in range(len(x)):
  if x[k:]+x[:k]==y:return x[:k]
 return None
def main():
 a=json.loads((R/"certificados/borromean_stage438_based_peripheral_words_all_tori.json").read_text())
 t=json.loads((R/"certificados/borromean_stage318_tietze_loop_reduction.json").read_text())
 n=json.loads((R/"certificados/borromean_stage330_cyclic_peripheral_markings.json").read_text())
 assert len(t["eliminations"])==670
 out=[]
 for c in a["components"]:
  j={"m1":1,"m2":2,"m3":3}[c["matched_wirtinger_meridian_line"]]
  phi=n["component_markings"][str(j)]["phi"];z={}
  for kind,v in c["peripheral_words"].items():
   w=[(g,int(s)) for g,s in v["based_word_in_common_core_pi1_generators"]]
   for e in t["eliminations"]:w=sub(w,e["generator"],[(g,int(s)) for g,s in e["expression"]])
   assert set(g for g,s in w)<={"g68","g665","g668"},(c["boundary_component"],kind)
   q=mapped(w,phi);z[kind]={"initial_length":v["word_length"],"three_generator_word":w,"wirtinger_word":q,"cyclic_reduced":cyclic(q)}
  mu=z["meridian_lift"]["wirtinger_word"];lo=z["longitude_kernel"]["wirtinger_word"]
  pref=[(g,int(s)) for g,s in n["component_markings"][str(j)]["peripheral_images"]["preferred_longitude"]]
  z["meridian_lift"]["conjugator_to_mj"]=conjugator(mu,[(f"m{j}",1)])
  z["longitude_kernel"]["conjugator_to_preferred"]=conjugator(lo,pref)
  z["longitude_kernel"]["conjugator_to_inverse_preferred"]=conjugator(lo,inv(pref))
  out.append({"boundary_component":c["boundary_component"],"wirtinger_component":j,"words":z})
 payload={"stage":439,"status":"verified_six_peripheral_words_reduced_to_wirtinger_generators","tietze_substitutions_replayed":670,"components":out,"limitations":["The Stage 318 substitutions are replayed, but its unrelated Stage 314 target remains inconclusive.","Failure of free-group conjugacy does not imply failure of conjugacy in the Wirtinger quotient; relators may permit additional conjugations.","No ambient isotopy to a diagram is asserted."],"verifier":"scripts/borromean_stage439_wirtinger_peripheral_reduction.py"}
 (R/"certificados/borromean_stage439_wirtinger_peripheral_reduction.json").write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
 for c in out:
  print("Boundary",c["boundary_component"],"m",c["wirtinger_component"])
  for k,v in c["words"].items():print(k,"length",len(v.get("wirtinger_word",[])),"conj_mu",v.get("conjugator_to_mj"),"conj_pref",v.get("conjugator_to_preferred"),"conj_inv_pref",v.get("conjugator_to_inverse_preferred"))
 print("Stage 439: PASS")
 print("CERTIFICATE_JSON_BEGIN");print(json.dumps(payload,indent=2,sort_keys=True));print("CERTIFICATE_JSON_END")
if __name__=="__main__":main()
