#!/usr/bin/env python3
"""Stage 579: exhaustive bounded-conjugator Laurent Alexander module filter.

For phi(m_i)=w_i*m_(i+1)^eps_i*w_i^-1, compute the abelianized Fox
Jacobian from the exact conjugation formula, then apply the Fox chain rule
to R2,R3. Test exact membership in their Laurent row module over
Z[x^±1,y^±1,z^±1]. Passing is necessary only, not sufficient for normal
closure membership.
"""
import itertools, json
from pathlib import Path
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
CERT=ROOT/"certificados"
OUT=CERT/"borromean_stage579_conjugated_laurent_module.json"
x,y,z=sp.symbols("x y z")
V=(x,y,z)
PRESENTATION="certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
SIGNS=((1,-1,-1),(-1,1,-1),(-1,-1,1))

def red(w):
    out=[]
    for a in w:
        if out and out[-1]==-a: out.pop()
        else: out.append(a)
    return tuple(out)

def inv(w): return tuple(-a for a in reversed(w))
def mul(*ws): return red(tuple(a for w in ws for a in w))
def conjugate(c,w): return mul(c,w,inv(c))
def parse(items):
    idx={"m1":1,"m2":2,"m3":3}
    return red(tuple((1 if e>0 else -1)*idx[g] for g,e in items))
def words_ball(radius):
    alphabet=(1,-1,2,-2,3,-3)
    out=[()]
    for n in range(1,radius+1):
        for w in itertools.product(alphabet,repeat=n):
            if all(w[i]!=-w[i+1] for i in range(n-1)):
                out.append(w)
    return out
def fox(word):
    d=[sp.Integer(0)]*3
    prefix=sp.Integer(1)
    for letter in word:
        i=abs(letter)-1
        if letter>0:
            d[i]=sp.expand(d[i]+prefix)
            prefix=sp.expand(prefix*V[i])
        else:
            d[i]=sp.expand(d[i]-prefix/V[i])
            prefix=sp.expand(prefix/V[i])
    return tuple(sp.cancel(q) for q in d)
def substitute_word(w,images):
    return red(tuple(a for letter in w for a in
        (images[abs(letter)] if letter>0 else inv(images[abs(letter)]))))
def abelian_substitution(expr,signs):
    # m1 -> m2^e1, m2 -> m3^e2, m3 -> m1^e3
    mapping={}
    for i,old in enumerate(V):
        target=V[(i+1)%3]
        mapping[old]=target**signs[i]
    return sp.cancel(expr.subs(mapping,simultaneous=True))
# Sparse exact Laurent polynomials: {(ex,ey,ez): integer coefficient}.
def to_laurent(expr):
    out={}
    for term in sp.expand(expr).as_ordered_terms():
        powers=term.as_powers_dict()
        key=tuple(int(powers.get(v,0)) for v in V)
        coeff=sp.simplify(term/(x**key[0]*y**key[1]*z**key[2]))
        if not coeff.is_Integer:
            raise AssertionError(f"non-integral Laurent coefficient: {coeff}")
        n=int(coeff)
        if n: out[key]=out.get(key,0)+n
    return {k:v for k,v in out.items() if v}

def ladd(a,b):
    out=dict(a)
    for k,v in b.items():
        out[k]=out.get(k,0)+v
        if not out[k]: del out[k]
    return out

def lscale(a,n):
    return {k:v*n for k,v in a.items() if v*n} if n else {}

def lmul(a,b):
    out={}
    for ka,va in a.items():
        for kb,vb in b.items():
            k=tuple(ka[i]+kb[i] for i in range(3))
            out[k]=out.get(k,0)+va*vb
    return {k:v for k,v in out.items() if v}

def lsum_products(a,b):
    out={}
    for p,q in zip(a,b):
        out=ladd(out,lmul(p,q))
    return out

def vanishes_at(poly,axis):
    grouped={}
    for key,coef in poly.items():
        other=key[:axis]+key[axis+1:]
        grouped[other]=grouped.get(other,0)+coef
    return all(v==0 for v in grouped.values())

def row_membership(v,r,s):
    # Base rows are r=(A,0,C), s=(D,E,0), where
    # C=-(x-1)(y-1)/x and E=(x-1)(z-1)/y.
    # Cramer coefficients a=v2/C and b=v1/E are Laurent exactly
    # when v2 vanishes at x=1,y=1 and v1 at x=1,z=1.
    A,C,D,E=r[0],r[2],s[0],s[1]
    if not (vanishes_at(v[2],0) and vanishes_at(v[2],1)
            and vanishes_at(v[1],0) and vanishes_at(v[1],2)):
        return False
    residual=ladd(lmul(lmul(C,E),v[0]),
                  lscale(lmul(lmul(E,A),v[2]),-1))
    residual=ladd(residual,lscale(lmul(lmul(C,D),v[1]),-1))
    return not residual


def main():
    data=json.loads((ROOT/PRESENTATION).read_text())
    rels={f"R{i}":parse(data["target_presentation"]["relators"][f"R{i}"])
          for i in (1,2,3)}
    base_r=tuple(to_laurent(q) for q in fox(rels["R2"]))\n    base_s=tuple(to_laurent(q) for q in fox(rels["R3"]))
    original={name:fox(rels[name]) for name in ("R2","R3")}
    ball=words_ball(2)
    # The Jacobian row for m_i depends only on its own conjugator and sign.
    # Cache these 3*2*37 rows once instead of recomputing them for every triple.
    jac_cache={}
    for i in (1,2,3):
        for eps in (-1,1):
            for w in ball:
                image=conjugate(w,((i%3+1)*eps,))
                jac_cache[(i,eps,w)]=tuple(to_laurent(q) for q in fox(image))
    substituted_cache={(name,signs):
        tuple(to_laurent(abelian_substitution(q,signs)) for q in original[name])
        for signs in SIGNS for name in ("R2","R3")}
    tested=passed=failed=0
    per_sign=[]
    first_failures=[]
    first_passes=[]
    for signs in SIGNS:
        n=p=0
        for ws in itertools.product(ball,repeat=3):
            # Exact abelianized Fox Jacobian: rows indexed by source generators.
            J=[jac_cache[(i,signs[i-1],ws[i-1])] for i in (1,2,3)]
            all_relators=True
            witnesses=[]
            for name in ("R2","R3"):
                substituted=substituted_cache[(name,signs)]
                row=tuple(lsum_products(substituted,[J[k][j] for k in range(3)]) for j in range(3))
                ok=row_membership(row,base_r,base_s)
                witnesses.append(ok)
                if not ok:
                    all_relators=False
                    if len(first_failures)<8:
                        first_failures.append({"signs":list(signs),
                            "conjugators":[list(w) for w in ws],
                            "relator":name,"fox_row":[str(q) for q in row]})
                    break
            tested+=1;n+=1
            if all_relators:
                passed+=1;p+=1
                if len(first_passes)<8:
                    first_passes.append({"signs":list(signs),
                        "conjugators":[list(w) for w in ws]})
            else: failed+=1
        per_sign.append({"signs":list(signs),"maps_tested":n,
                         "maps_passing_both_independent_relator_tests":p,
                         "maps_rejected":n-p})
    payload={
      "stage":579,
      "status":"exhaustive_bounded_conjugator_laurent_module_filter_completed",
      "input":PRESENTATION,
      "ring":"Z[x^±1,y^±1,z^±1]",
      "presentation_relators_tested":["R2","R3"],
      "why_two_relators":"Stage 329 certifies R1 in the normal closure of R2,R3.",
      "candidate_family":"m_i -> w_i*m_(i+1)^epsilon_i*w_i^-1",
      "search":{"sign_patterns":[list(q) for q in SIGNS],
        "generator_conjugator_radius":2,
        "reduced_words_per_generator":len(ball),
        "maps_per_sign_pattern":len(ball)**3,
        "total_maps":tested},
      "method":{
        "fox_convention":"Left Fox D(uv)=D(u)+uD(v)",
        "jacobian":"J_phi[i,j] = abelianized D_j(phi(m_i)); computed from actual conjugated words and cached by generator, sign, and conjugator.",
        "chain_rule":"D(phi(R)) = phi(D(R)) * J_phi, with phi on Laurent coefficients induced by the signed cyclic abelianization.",
        "membership":"Exact sparse Laurent arithmetic: divisibility by (x-1)(y-1) and (x-1)(z-1), followed by an exact cross-multiplied third-coordinate identity; equivalent to Cramer membership for these base rows.",
        "necessary_not_sufficient":True},
      "summary":{"maps_tested":tested,
        "maps_passing_both_independent_relator_tests":passed,
        "maps_rejected_by_laurent_module_obstruction":failed,
        "full_normal_closure_decided":False,
        "automorphism_group_classified":False},
      "per_sign_pattern":per_sign,
      "sample_survivors":first_passes,
      "sample_rejections":first_failures,
      "limitations":[
        "This is an exhaustive search only within the three sign patterns and radius-two generator-conjugator family.",
        "The module-membership condition is necessary, not sufficient, for normal-closure membership.",
        "R1 is omitted as a test because Stage 329 certifies it as redundant in the normal closure of R2,R3.",
        "A surviving map is not thereby a group endomorphism or automorphism; van Kampen certificates and inverse-map checks remain necessary.",
        "No ambient homeomorphism or isotopy is established."
      ],
      "next":"Stage 580 should apply bounded van Kampen filling tests to the Laurent-module survivors, increasing the cell budget only for candidates that pass this necessary algebraic filter."
    }
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload,indent=2,ensure_ascii=False))

if __name__=="__main__": main()
