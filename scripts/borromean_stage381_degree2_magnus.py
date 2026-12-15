#!/usr/bin/env python3
"""Stage 381: degree-two Magnus / class-two nilpotent comparison."""
import json, math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
W=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
B=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
CERT=ROOT/"certificados/borromean_stage381_degree2_magnus.json"

def degree2(word,gens):
    linear=[0]*3
    q=[[0]*3 for _ in range(3)]
    for g,e in word:
        i=gens.index(g)
        # Multiply the current Magnus polynomial by (1+X_i) or
        # (1-X_i+X_i^2), retaining degrees <= 2.
        old=linear[:]
        if e==1:
            for a in range(3): q[a][i]+=old[a]
            q[i][i]+=1
            linear[i]+=1
        elif e==-1:
            for a in range(3): q[a][i]-=old[a]
            q[i][i]+=1
            linear[i]-=1
        else: raise ValueError("letters must have exponent +/-1")
    antisym=[q[0][1]-q[1][0],q[0][2]-q[2][0],q[1][2]-q[2][1]]
    return linear,antisym,q
def det2(a,b,i,j): return a[i]*b[j]-a[j]*b[i]
def gcd_list(vals):
    g=0
    for x in vals:g=math.gcd(g,abs(x))
    return g
def det3(A):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])
            -A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
            +A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))
def analyze(relators,gens):
    details={}; rows=[]
    for name,word in relators.items():
        lin,vec,q=degree2(word,gens)
        details[name]={"linear_part":lin,"commutator_coordinates":vec,"quadratic_tensor":q}
        rows.append(vec)
    minors=[]
    for i in range(len(rows)):
        for j in range(i+1,len(rows)):
            for a in range(3):
                for b in range(a+1,3):
                    minors.append(det2(rows[i],rows[j],a,b))
    normal=[1,-1,1]
    orthogonal=all(sum(x*y for x,y in zip(row,normal))==0 for row in rows)
    return {"details":details,"matrix":rows,"rank_over_Q":3 if len(rows)==3 and det3(rows)!=0 else (2 if gcd_list(minors)!=0 else 1 if any(any(row) for row in rows) else 0),
      "gcd_of_all_2x2_minors":gcd_list(minors),"primitive_rank_two_lattice":gcd_list(minors)==1,
      "common_primitive_normal_vector":normal,"all_rows_orthogonal_to_normal":orthogonal}
def main():
    w=json.loads(W.read_text()); b=json.loads(B.read_text())
    wr=w["target_presentation"]["relators"]
    cr={k:[[g.replace("x","m"),e] for g,e in v] for k,v in b["borromean_filling"]["closure_relators"].items()}
    Wres=analyze(wr,["m1","m2","m3"]); Cres=analyze(cr,["m1","m2","m3"])
    result={"stage":381,"method":"degree-two Magnus expansion, equivalently induced relator classes in gamma_2(F3)/gamma_3(F3)",
      "commutator_basis":["[m1,m2]","[m1,m3]","[m2,m3]"],
      "wirtinger":Wres,"candidate":Cres,
      "comparison":{"both_have_zero_linear_part":all(x==[0,0,0] for x in [v["linear_part"] for v in Wres["details"].values()]+[v["linear_part"] for v in Cres["details"].values()]),
        "same_full_primitive_rank_two_lattice":Wres["primitive_rank_two_lattice"] and Cres["primitive_rank_two_lattice"] and Wres["common_primitive_normal_vector"]==Cres["common_primitive_normal_vector"] and Wres["all_rows_orthogonal_to_normal"] and Cres["all_rows_orthogonal_to_normal"],
        "normal_vector":[1,-1,1]},
      "interpretation":"The relator images generate the same primitive rank-two sublattice in gamma_2(F3)/gamma_3(F3), namely the kernel of (a,b,c) -> a-b+c. Thus this class-two nilpotent quotient comparison yields no obstruction distinguishing the presentations.",
      "limitations":"Agreement in the class-two nilpotent quotient does not imply equality or isomorphism of the original groups, equality of normal closures, or peripheral equivalence."}
    print(json.dumps(result,indent=2,sort_keys=True))
    cert=json.loads(CERT.read_text())
    assert cert["stage"]==381
    assert cert["wirtinger"]["matrix"]==Wres["matrix"]
    assert cert["candidate"]["matrix"]==Cres["matrix"]
    assert cert["wirtinger"]["gcd_of_all_2x2_minors"]==Wres["gcd_of_all_2x2_minors"]
    assert cert["candidate"]["gcd_of_all_2x2_minors"]==Cres["gcd_of_all_2x2_minors"]
    assert cert["comparison"]==result["comparison"]
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":main()
