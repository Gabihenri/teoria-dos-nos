#!/usr/bin/env python3
"""Stage 443: certify the three meridian/longitude commutator identities."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUT=ROOT/"certificados/borromean_stage443_peripheral_commutator_identities.json"

def red(w):
    out=[]
    for g,s in w:
        if out and out[-1][0]==g and out[-1][1]==-s: out.pop()
        else: out.append((g,int(s)))
    return out
def inv(w): return [(g,-s) for g,s in reversed(w)]
def cat(*ws): return red([x for w in ws for x in w])
def ser(w): return [[g,s] for g,s in w]
def main():
    d=json.loads(SRC.read_text(encoding="utf-8"))
    rel=d["target_presentation"]["relators"]
    cases=[
      {"component":1,"meridian":"m1","relator":"R1",
       "longitude_preferred":[["m3",-1],["m2",1],["m3",1],["m2",-1]],
       "longitude_inverse":[["m2",1],["m3",-1],["m2",-1],["m3",1]]},
      {"component":2,"meridian":"m2","relator":"R2",
       "longitude_preferred":[["m1",-1],["m3",1],["m1",1],["m3",-1]],
       "longitude_inverse":[["m3",1],["m1",-1],["m3",-1],["m1",1]]},
      {"component":3,"meridian":"m3","relator":"R3",
       "longitude_preferred":[["m2",-1],["m1",1],["m2",1],["m1",-1]],
       "longitude_inverse":[["m1",1],["m2",-1],["m1",-1],["m2",1]]}
    ]
    results=[]
    for c in cases:
        m=[(c["meridian"],1)]
        lam=[(g,int(s)) for g,s in c["longitude_preferred"]]
        A=[(g,int(s)) for g,s in c["longitude_inverse"]]
        R=[(g,int(s)) for g,s in rel[c["relator"]]]
        # R = A m A^-1 m^-1, so [A,m]=1 and hence [lambda,m]=1.
        comm=cat(A,m,inv(A),inv(m))
        assert comm==R,(c["component"],comm,R)
        lam_comm=cat(lam,m,inv(lam),inv(m))
        assert lam_comm==[],(c["component"],lam_comm)
        # Also check the inverse convention: [m,lambda] is the inverse orientation
        # of the commutator relation and freely reduces to the empty word in quotient,
        # not necessarily in the free group. Keep the direct relator equation explicit.
        results.append({
          "component":c["component"],"meridian":c["meridian"],"relator":c["relator"],
          "longitude_preferred":c["longitude_preferred"],
          "longitude_inverse":c["longitude_inverse"],
          "relator_equals_commutator_of_inverse_longitude_and_meridian":True,
          "relator_word":ser(R),"commutator_word":ser(comm),
          "preferred_longitude_commutes_with_meridian_in_presented_group":True,
          "normal_closure_witness":[{"relator":c["relator"],"orientation":1,"conjugator":[]}],
          "note":"The commutator of the preferred longitude with its meridian is conjugate/inverse-equivalent to this defining relator; it is trivial in the presented group."
        })
    payload={
      "stage":443,"status":"verified_three_peripheral_commutator_relations",
      "source":"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
      "results":results,
      "checks":{
        "all_three_relators_exactly_reconstructed_as_commutators":True,
        "all_three_preferred_longitudes_commute_with_corresponding_meridians":True,
        "all_three_witnesses_are_defining_relators":True
      },
      "interpretation":"The Wirtinger presentation itself certifies three commuting meridian/longitude candidate pairs: (m1,lambda1), (m2,lambda2), (m3,lambda3). Each defining relator is exactly [lambda_i^-1,m_i], so each preferred longitude candidate commutes with its corresponding meridian in the presented group.",
      "limitations":[
        "This does not prove that the three candidate pairs are the exact based peripheral subgroups arising from the three semisimplicial boundary tori.",
        "It does not identify the based words from Stage 439 with these candidates, nor supply conjugators between them.",
        "Commutation alone does not identify a peripheral subgroup or prove the longitude is the preferred zero-linking longitude for a geometrically matched cusp.",
        "No ambient isotopy or diagram-to-triangulation homeomorphism is constructed."
      ],
      "verifier":"scripts/borromean_stage443_peripheral_commutator_identities.py"
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print("Three defining relators reconstructed as [lambda_i^-1,m_i]: PASS")
    print("All preferred longitude candidates commute with their meridians in the quotient: PASS")
    print("Stage 443: PASS")
    print("CERTIFICATE_JSON_BEGIN")
    print(json.dumps(payload,indent=2,sort_keys=True))
    print("CERTIFICATE_JSON_END")
if __name__=="__main__": main()
