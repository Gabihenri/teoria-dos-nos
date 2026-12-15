#!/usr/bin/env python3
"""Stage 382: exact noncommutative Magnus expansion through degree three."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
W=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
B=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
CERT=ROOT/"certificados/borromean_stage382_magnus_degree3.json"
GENERATORS=["m1","m2","m3"]
MATCHES={"R1":"r1","R2":"r2","R3":"r3"}

def multiply_truncated(left, right, max_degree=3):
    out={}
    for a,ca in left.items():
        for b,cb in right.items():
            word=a+b
            if len(word)<=max_degree:
                out[word]=out.get(word,0)+ca*cb
    return {word:value for word,value in out.items() if value}

def magnus(word, generators=GENERATORS):
    polynomial={"":1}
    for generator, exponent in word:
        i=str(generators.index(generator))
        if exponent==1:
            factor={"":1,i:1}
        elif exponent==-1:
            factor={"":1,i:-1,i+i:1,i+i+i:-1}
        else:
            raise ValueError(f"invalid exponent {exponent}")
        polynomial=multiply_truncated(polynomial,factor)
    return polynomial

def homogeneous(polynomial, degree):
    return {word:value for word,value in sorted(polynomial.items()) if len(word)==degree}

def analyze(relators, generators=GENERATORS):
    result={}
    for name,word in relators.items():
        p=magnus(word,generators)
        result[name]={
            "linear":homogeneous(p,1),
            "quadratic":homogeneous(p,2),
            "cubic":homogeneous(p,3),
        }
    return result

def main():
    w=json.loads(W.read_text())
    b=json.loads(B.read_text())
    wr=w["target_presentation"]["relators"]
    cr={name:[[g.replace("x","m"),e] for g,e in word]
        for name,word in b["borromean_filling"]["closure_relators"].items()}
    wa=analyze(wr)
    ca=analyze(cr)
    comparisons={}
    for left,right in MATCHES.items():
        wl=wa[left]; cright=ca[right]
        assert wl["linear"]=={} and wl["quadratic"]=={}
        assert cright["linear"]=={} and cright["quadratic"]=={}
        neg={monomial:-coefficient for monomial,coefficient in wl["cubic"].items()}
        assert cright["cubic"]==neg, (left,right,wl["cubic"],cright["cubic"])
        comparisons[left+"="+right]={
            "lower_degrees_vanish_for_both":True,
            "candidate_cubic_is_negative_wirtinger_cubic":True,
            "wirtinger_cubic":wl["cubic"],
            "candidate_cubic":cright["cubic"],
        }
    result={
        "stage":382,
        "method":"noncommutative Magnus expansion over Z, truncated after total degree 3",
        "substitution":{"positive":"m_i -> 1+X_i","negative":"m_i^-1 -> 1-X_i+X_i^2-X_i^3"},
        "generator_order":GENERATORS,
        "relator_correspondence":MATCHES,
        "wirtinger":wa,
        "candidate":ca,
        "comparison":comparisons,
        "conclusion":"Every relator has zero degree-one and degree-two terms; corresponding relators have opposite degree-three homogeneous Magnus terms. Thus their initial classes in gamma_3(F_3)/gamma_4(F_3) agree up to sign, and this degree-three comparison gives no obstruction.",
        "limitations":"This is a comparison of leading Magnus classes for the displayed relators, not a proof that the normal closures, presented groups, or peripheral structures are equivalent."
    }
    cert=json.loads(CERT.read_text())
    assert cert==result
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":
    main()
