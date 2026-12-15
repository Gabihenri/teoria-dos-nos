#!/usr/bin/env python3
"""Stage 568: compatibility of component orientations, signed Gauss data and C3."""
from __future__ import annotations
import itertools, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
MATRIX_PATH=ROOT/"certificados/borromean_stage366_equivariant_linking_matrix.json"
GAUSS_PATH=ROOT/"certificados/borromean_stage368_signed_gauss_code.json"
OUT=ROOT/"certificados/borromean_c3_orientation_compatibility_stage568.json"
COMPONENTS=["L1","L2","L3","A"]
NEXT={"L1":"L2","L2":"L3","L3":"L1","A":"A"}
GAUSS_COMPONENT={"L1":"component_1","L2":"component_2","L3":"component_3"}
CROSSING_NEXT={"C2":"C3","C3":"C1","C1":"C2","C4":"C5","C5":"C6","C6":"C4"}
CROSSING_COMPONENTS={
 "C1":{"L1","L3"},"C6":{"L1","L3"},
 "C2":{"L1","L2"},"C4":{"L1","L2"},
 "C3":{"L2","L3"},"C5":{"L2","L3"}
}

def oriented_matrix(matrix, signs):
    return [[signs[i]*matrix[i][j]*signs[j] for j in range(len(signs))] for i in range(len(signs))]

def c3_matrix_invariant(matrix):
    for i in range(4):
        for j in range(4):
            ni=(i+1)%3 if i<3 else 3
            nj=(j+1)%3 if j<3 else 3
            if matrix[i][j]!=matrix[ni][nj]:
                return False
    return True

def gauss_events(cert):
    words=cert["signed_gauss_words"]
    return {component:words[gauss_component] for component,gauss_component in GAUSS_COMPONENT.items()}

def verify_gauss_deck(words, signs):
    # Under C3, component i maps to i+1 and crossing labels follow the
    # incidence-preserving orbit C2->C3->C1 and C4->C5->C6.
    lookup={}
    for component,events in words.items():
        for e in events:
            lookup[(component,e["crossing"])]=(e["encounter"],e["sign"])
    for component in ("L1","L2","L3"):
        target=NEXT[component]
        for e in words[component]:
            crossing=e["crossing"]
            target_crossing=CROSSING_NEXT[crossing]
            target_event=lookup[(target,target_crossing)]
            expected_sign=e["sign"]*signs[component]*signs[target]
            if target_event!=(e["encounter"],expected_sign):
                return False
    return True

def main():
    matrix_cert=json.loads(MATRIX_PATH.read_text())
    gauss_cert=json.loads(GAUSS_PATH.read_text())
    base=matrix_cert["linking_matrix"]
    assert matrix_cert["component_order"]==COMPONENTS
    assert base==[[0,0,0,1],[0,0,0,1],[0,0,0,1],[1,1,1,0]]
    words=gauss_events(gauss_cert)
    assert set(CROSSING_NEXT)==set(CROSSING_COMPONENTS)
    # Audit the crossing-label orbit itself and all O/U incidences.
    event_lookup={}
    for comp,events in words.items():
        for e in events:
            event_lookup[(comp,e["crossing"])]=(e["encounter"],e["sign"])
    for comp in ("L1","L2","L3"):
        for e in words[comp]:
            assert (NEXT[comp],CROSSING_NEXT[e["crossing"]]) in event_lookup
            assert event_lookup[(NEXT[comp],CROSSING_NEXT[e["crossing"]])][0]==e["encounter"]
    base_gauss_equivariant=verify_gauss_deck(words,{c:1 for c in COMPONENTS})
    assert base_gauss_equivariant

    cases=[]
    preserving=[]
    for bits in itertools.product((-1,1),repeat=4):
        signs=dict(zip(COMPONENTS,bits))
        transformed=oriented_matrix(base,bits)
        matrix_ok=c3_matrix_invariant(transformed)
        gauss_ok=verify_gauss_deck(words,signs)
        # Signed permutation action on H1 in the reoriented meridian basis:
        # Q = D^{-1} P D = D P D; it remains order three for every D.
        q=[]
        for i,component in enumerate(COMPONENTS):
            row=[]
            for j,target in enumerate(COMPONENTS):
                p=1 if NEXT[target]==component else 0
                row.append(signs[COMPONENTS[i]]*p*signs[COMPONENTS[j]])
            q.append(row)
        q2=[[sum(q[i][k]*q[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
        q3=[[sum(q2[i][k]*q[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
        identity=[[int(i==j) for j in range(4)] for i in range(4)]
        assert q3==identity
        orientation_preserved=(signs["L1"]==signs["L2"]==signs["L3"])
        assert matrix_ok==orientation_preserved
        assert gauss_ok==orientation_preserved
        row={"orientation_signs":signs,"linking_matrix":transformed,
             "linking_matrix_C3_invariant":matrix_ok,
             "signed_gauss_C3_equivariant":gauss_ok,
             "signed_deck_matrix":q,"signed_deck_action_has_order_three":True,
             "oriented_C3_compatible":orientation_preserved}
        cases.append(row)
        if orientation_preserved: preserving.append(signs)
    assert len(cases)==16 and len(preserving)==4

    # Explicitly check the C3 action on crossing orbits: two 3-cycles,
    # preserving encounter type and crossing sign at the compatible base marking.
    crossing_orbits=[["C1","C2","C3"],["C4","C5","C6"]]
    for orbit in crossing_orbits:
        assert [CROSSING_NEXT[x] for x in orbit]==orbit[1:]+orbit[:1]
    payload={
      "stage":568,"status":"c3_orientation_compatibility_verified",
      "inputs":{"linking_matrix":"certificados/borromean_stage366_equivariant_linking_matrix.json",
                "signed_gauss_code":"certificados/borromean_stage368_signed_gauss_code.json",
                "orientation_action":"certificados/multicomponent_gauss_orientation_stage567.json"},
      "component_order":COMPONENTS,"deck_permutation":NEXT,
      "crossing_deck_permutation":CROSSING_NEXT,
      "crossing_orbits":crossing_orbits,
      "base_signed_gauss_is_C3_equivariant":base_gauss_equivariant,
      "orientation_cases":cases,
      "summary":{"all_four_component_orientation_choices_checked":16,
                 "choices_preserving_oriented_C3":len(preserving),
                 "choices_breaking_oriented_C3":12,
                 "preserving_condition":"e_L1=e_L2=e_L3; e_A is independent",
                 "matrix_and_signed_gauss_agree_on_compatibility":True,
                 "signed_deck_action_has_order_three_for_all_choices":True},
      "mathematical_interpretation":[
        "The unoriented deck permutation remains C3 for all orientation-coordinate choices.",
        "In the reoriented basis the action is conjugated by D and still has order three.",
        "The oriented link marking is C3-compatible exactly when the three Borromean component orientations agree; the axis orientation is independent because the deck action fixes A.",
        "The same condition is detected by invariance of the full linking matrix and equivariance of the signed Gauss code."
      ],
      "limitations":[
        "The Gauss certificate covers the three Borromean components only; the axis A is represented in the four-component linking matrix but not in the Gauss diagram.",
        "This verifies combinatorial and H1-level compatibility, not an equivariant ambient isotopy or a lift to the full nonabelian peripheral group.",
        "The crossing-label permutation is checked against the fixed Stage 368 signed diagram; no general diagram automorphism solver is implemented."
      ],
      "verifier":"scripts/borromean_c3_orientation_compatibility_stage568.py"
    }
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print("Stage 368 signed Gauss code is C3-equivariant: PASS")
    print("All 16 orientation choices preserve an order-three signed action: PASS")
    print("Exactly 4 choices preserve the oriented C3 marking: PASS")
    print("Matrix and Gauss criteria agree: PASS")
    print("Stage 568: PASS")
if __name__=="__main__": main()

# Re-run after the Stage 568 workflow and certificate are present on main.

# Verify the finalized Stage 568 certificate after the indexing correction.
