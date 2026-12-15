#!/usr/bin/env python3
"""Stage 577: finite-character Fox-derivative obstruction for signed cyclic maps.

If a substituted relator belongs to the normal closure of the presentation
relators, its evaluated Fox derivative row must lie in the row span of the
evaluated presentation Fox matrix at every abelian character.  We test this
necessary condition over F_5 at a deterministic set of rank-two characters.
A failure is a rigorous obstruction for that candidate map; passing is not
sufficient for normal-closure membership.
"""
import itertools, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CERT=ROOT/"certificados"
OUT=CERT/"borromean_stage577_finite_character_fox_obstruction.json"
P=5

def red(w):
    out=[]
    for x in w:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)

def inv(w): return tuple(-x for x in reversed(w))
def mul(*ws): return red(tuple(x for w in ws for x in w))
def conjugate(c,w): return mul(c,w,inv(c))
def sub(w,images):
    return red(tuple(x for a in w for x in
        (images[abs(a)] if a>0 else inv(images[abs(a)]))))

def parse_word(word):
    return red(tuple((1 if e>0 else -1)*int(g[1:])
                     for g,e in word))

def words_ball(radius):
    alphabet=(1,-1,2,-2,3,-3)
    out=[()]
    for n in range(1,radius+1):
        for w in itertools.product(alphabet,repeat=n):
            if all(w[i]!=-w[i+1] for i in range(n-1)):
                out.append(w)
    return out

def images_for(signs,ws):
    return {i:conjugate(ws[i-1],((i%3+1)*signs[i-1],))
            for i in (1,2,3)}

def exponent_sums(word):
    out=[0,0,0]
    for letter in word:
        out[abs(letter)-1] += 1 if letter>0 else -1
    return tuple(out)

def fox_eval(word,character):
    """Return (D_1(w),D_2(w),D_3(w)) evaluated at a F_5 character."""
    prefix=1
    d=[0,0,0]
    for letter in word:
        i=abs(letter)-1
        if letter>0:
            d[i]=(d[i]+prefix)%P
            prefix=(prefix*character[i])%P
        else:
            invchar=pow(character[i],-1,P)
            d[i]=(d[i]-prefix*invchar)%P
            prefix=(prefix*invchar)%P
    return tuple(d)

def rref_basis(rows):
    a=[[v%P for v in row] for row in rows if any(v%P for v in row)]
    pivots=[]
    r=0
    for c in range(3):
        pivot=next((i for i in range(r,len(a)) if a[i][c]),None)
        if pivot is None: continue
        a[r],a[pivot]=a[pivot],a[r]
        scale=pow(a[r][c],-1,P)
        a[r]=[(v*scale)%P for v in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][c]:
                factor=a[i][c]
                a[i]=[(a[i][j]-factor*a[r][j])%P for j in range(3)]
        pivots.append(c)
        r+=1
        if r==len(a): break
    return a[:r],pivots

def in_row_span(vector,basis,pivots):
    v=[x%P for x in vector]
    for row,pivot in zip(basis,pivots):
        if v[pivot]:
            factor=v[pivot]
            v=[(v[j]-factor*row[j])%P for j in range(3)]
    return not any(v)

def main():
    stage329=json.loads((CERT/"borromean_stage329_explicit_wirtinger_isomorphism.json").read_text())
    rels=[parse_word(stage329["target_presentation"]["relators"][f"R{i}"])
          for i in (1,2,3)]
    chars=[]
    for character in itertools.product((1,2,3,4),repeat=3):
        rows=[fox_eval(r,character) for r in rels]
        basis,pivots=rref_basis(rows)
        if len(basis)==2:
            boundary=[(v-1)%P for v in character]
            assert any(boundary)
            assert all(sum(rows[i][j]*boundary[j] for j in range(3))%P==0
                       for i in range(3))
            chars.append({"character":list(character),
                          "fox_matrix": [list(x) for x in rows],
                          "basis":basis,"pivots":pivots,
                          "augmentation_boundary":boundary,
                          "row_space_equals_augmentation_kernel":True})
        if len(chars)==4: break
    assert len(chars)==4, "Could not find four rank-two characters over F_5"

    assert all(exponent_sums(r)==(0,0,0) for r in rels)
    gen_ball=words_ball(2)
    sign_cases=((1,-1,-1),(-1,1,-1),(-1,-1,1))
    tested=0
    rejected=0
    passed_all=0
    per_sign=[]
    witnesses=[]
    for signs in sign_cases:
        counts={"signs":list(signs),"maps_tested":0,
                "rejected_by_fox":0,"passed_all_four_characters":0}
        for ws in itertools.product(gen_ball,repeat=3):
            tested+=1
            counts["maps_tested"]+=1
            images=images_for(signs,ws)
            substituted=[sub(r,images) for r in rels]
            assert all(exponent_sums(w)==(0,0,0) for w in substituted)
            failure=None
            for ci,item in enumerate(chars):
                for ri,w in enumerate(substituted):
                    row=fox_eval(w,item["character"])
                    if not in_row_span(row,item["basis"],item["pivots"]):
                        failure={"character_index":ci,
                                 "character":item["character"],
                                 "relator":f"R{ri+1}",
                                 "fox_derivative_row":list(row)}
                        break
                if failure: break
            if failure:
                rejected+=1
                counts["rejected_by_fox"]+=1
                if len(witnesses)<12:
                    witnesses.append({"signs":list(signs),
                        "generator_conjugators":[list(w) for w in ws],
                        "obstruction":failure})
            else:
                passed_all+=1
                counts["passed_all_four_characters"]+=1
        per_sign.append(counts)

    payload={
      "stage":577,
      "status":"finite_character_fox_obstruction_search_completed",
      "input":"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
      "presentation":{"generators":["m1","m2","m3"],
        "relators":["R1","R2","R3"]},
      "method":{
        "coefficient_field":"F_5",
        "fox_convention":"D_i(x_j)=delta_ij; D_i(x_j^-1)=-delta_ij*x_j^-1; D_i(uv)=D_i(u)+u*D_i(v)",
        "necessary_condition":"If phi(R_k) lies in the normal closure of R1,R2,R3, then its evaluated Fox derivative row lies in the row span of the evaluated presentation Fox matrix at every abelian character.",
        "characters":[{"values":x["character"],"fox_matrix":x["fox_matrix"],
                       "row_space_basis":x["basis"],"pivot_columns":x["pivots"],
                       "augmentation_boundary":x["augmentation_boundary"],
                       "row_space_equals_augmentation_kernel":x["row_space_equals_augmentation_kernel"]}
                      for x in chars],
        "vacuity_diagnosis":"Every presentation relator has zero exponent-sum vector, and conjugating a signed generator image does not change its abelianization. Thus every substituted relator also has zero exponent-sum vector. Fox's fundamental identity places its specialized derivative row in the kernel of the augmentation boundary (rho(m1)-1,rho(m2)-1,rho(m3)-1). At each selected character the presentation Fox row space has dimension two and equals this same kernel. Therefore this finite-character row-space test is forced to pass for every candidate in the searched class; it cannot prune them.",
        "character_count":len(chars),
        "candidate_form":"m_i -> w_i*m_(i+1)^epsilon_i*w_i^-1",
        "generator_conjugator_radius":2,
        "generator_conjugators_per_generator":len(gen_ball),
        "sign_patterns":[list(x) for x in sign_cases]
      },
      "summary":{"candidate_maps_tested":tested,
        "maps_rejected_by_at_least_one_Fox_specialization":rejected,
        "maps_passing_all_four_specializations":passed_all,
        "full_normal_closure_decided":False,
        "automorphism_group_classified":False},
      "per_sign_pattern":per_sign,
      "sample_obstructions":witnesses,
      "diagnosis_checks":{
        "presentation_relators_have_zero_exponent_sums":True,
        "all_substituted_relators_have_zero_exponent_sums_for_every_tested_map":True,
        "all_four_character_row_spaces_equal_augmentation_kernels":True,
        "finite_character_test_is_vacuous_for_this_candidate_class":True
      },
      "limitations":[
        "The Fox row-space test at finitely many characters is necessary, not sufficient, for membership in the full normal closure.",
        "Passing all four specializations does not prove that a candidate descends to the presented group.",
        "The search covers only the three signed cyclic patterns and generator conjugators of length at most two.",
        "No claim is made about arbitrary automorphisms or ambient homeomorphisms."
      ],
      "next":"Stage 578 should move to the full Laurent-polynomial Alexander module and identify the additional module relations not captured by the augmentation boundary; finite-character row-space testing is not useful for this candidate class."
    }
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload,indent=2,ensure_ascii=False))

if __name__=="__main__": main()
