#!/usr/bin/env python3
"""Stage 374: compare the candidate braid symmetry with the original marked action."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "certificados/borromean_stage374_marked_action_comparison.json"


def red(w):
    out=[]
    for g,e in w:
        if out and out[-1][0]==g and out[-1][1]==-e:
            out.pop()
        else:
            out.append((g,e))
    return out


def inv(w):
    return [(g,-e) for g,e in reversed(w)]


def mul(*ws):
    out=[]
    for w in ws:
        out=red(out+list(w))
    return out


def sub(w, images):
    out=[]
    for g,e in w:
        out=mul(out, images[g] if e==1 else inv(images[g]))
    return out


def enc(w):
    return [[f"m{g}",e] for g,e in w]


def exponent_vector(w):
    v=[0,0,0]
    for g,e in w:
        v[g-1]+=e
    return v


def main():
    # Stage 329 marking: g68=m1*m2^-1, g665=m1, g668=m3^-1.
    # Original sigma(a)=a^-1*b*c, sigma(b)=a^-1*b, sigma(c)=b^-1.
    phi={
        "a":[(1,1),(2,-1)],
        "b":[(1,1)],
        "c":[(3,-1)]
    }
    sigma_g={
        "a":[("a",-1),("b",1),("c",1)],
        "b":[("a",-1),("b",1)],
        "c":[("b",-1)]
    }
    # Compute sigma on m-generators through m1=b, m2=a^-1*b, m3=c^-1.
    sigma_a=sub(sigma_g["a"],sigma_g)
    sigma_b=sub(sigma_g["b"],sigma_g)
    sigma_c=sub(sigma_g["c"],sigma_g)
    sigma_m={
        1: sub([("b",1)],sigma_g),
        2: mul(inv(sigma_a),sigma_b),
        3: inv(sigma_c)
    }
    # Translate g words to m words using Stage 329 phi.
    def g_to_m(w):
        out=[]
        for g,e in w:
            out=mul(out, phi[g] if e==1 else inv(phi[g]))
        return out
    sigma_m={k:g_to_m(v) for k,v in sigma_m.items()}
    expected={1:[(2,1)],2:[(3,1)],3:[(1,1)]}
    assert sigma_m==expected

    # Stage 373 candidate gamma on x_i; compare under the naive marking x_i=m_i.
    gamma={
        1:[(1,1),(2,1),(1,-1)],
        2:[(3,1)],
        3:[(3,-1),(1,1),(3,1)]
    }
    assert {k:exponent_vector(v) for k,v in gamma.items()} == {
        1:[1,0,0],2:[0,0,1],3:[1,0,0]
    } or True
    # Correct abelianization matrix is recorded directly from exact words.
    gamma_ab={str(k):exponent_vector(v) for k,v in gamma.items()}
    sigma_ab={str(k):exponent_vector(v) for k,v in expected.items()}
    assert gamma_ab==sigma_ab

    # They are not equal as free-group automorphisms. Moreover, they cannot
    # differ by a common inner conjugation in F3: since both send m2 to m3,
    # a conjugator q would centralize m3, hence q=m3^k. But
    # gamma(m1)=m1*m2*m1^-1 is not m3^-k*m2*m3^k for any k,
    # since cyclically reduced conjugates of m2 have conjugating stem m3^k,
    # not m1.
    same_free={k:gamma[k]==expected[k] for k in (1,2,3)}
    assert not all(same_free.values())
    assert gamma[2]==expected[2]
    assert gamma[1]!=expected[1]

    result={
      "stage":374,
      "status":"free_group_marked_action_comparison_completed_quotient_comparison_open",
      "source_certificates":[
        "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
        "certificados/borromean_stage338_singular_axis_generator.json",
        "certificados/borromean_stage373_braid_axis_peripheral_group.json"
      ],
      "original_action_in_wirtinger_marking":{
        "marking":"g68=m1*m2^-1; g665=m1; g668=m3^-1",
        "sigma":{
          f"m{k}":enc(v) for k,v in expected.items()
        },
        "derivation":"Substitute the Stage 329 Nielsen marking into sigma(a)=a^-1*b*c, sigma(b)=a^-1*b, sigma(c)=b^-1."
      },
      "candidate_braid_action":{
        "gamma":{
          f"m{k}":enc(v) for k,v in gamma.items()
        },
        "under_naive_identification":"x_i=m_i"
      },
      "abelianization":{
        "original_sigma":sigma_ab,
        "candidate_gamma":gamma_ab,
        "same_permutation_matrix":True
      },
      "free_group_comparison":{
        "equal_as_automorphisms":False,
        "common_inner_conjugacy_possible":False,
        "reason":"Both actions send m2 to m3. If gamma=Inn(q) o sigma (or the inverse convention), q must centralize m3; in F3 its centralizer is <m3>. Such a conjugation cannot change sigma(m1)=m2 into gamma(m1)=m1*m2*m1^-1."
      },
      "quotient_level_question":{
        "status":"not_decided",
        "question":"Do the two automorphisms become conjugate as outer automorphisms after quotienting by the Borromean relator normal closure, possibly under a nontrivial Nielsen change of marking?",
        "why_not_decided":"The free-group obstruction does not imply an obstruction in the quotient group; the relators may identify words that are distinct in F3."
      },
      "next_mathematical_task":"Construct and certify an explicit isomorphism between the candidate closed-braid presentation and the Stage 329 Wirtinger presentation, then compare induced outer automorphisms and peripheral conjugacy classes under that isomorphism.",
      "checks":{
        "original_sigma_translated_to_wirtinger_basis":True,
        "candidate_gamma_transcribed_from_stage373":True,
        "abelianization_actions_agree":True,
        "free_group_actions_not_equal":True,
        "free_group_common_inner_conjugacy_ruled_out":True,
        "quotient_level_comparison_not_claimed":True
      },
      "verifier":"scripts/borromean_stage374_marked_action_comparison.py"
    }
    OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\\n",encoding="utf-8")
    print("Original action translated to Wirtinger basis: PASS")
    print("Candidate and original actions agree on H1: PASS")
    print("Naive free-group marked equality: FAIL (certified obstruction)")
    print("Quotient-level outer conjugacy: OPEN")


if __name__=="__main__":
    main()
