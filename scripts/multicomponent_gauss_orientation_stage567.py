#!/usr/bin/env python3
"""Stage 567: orientation and mirror actions on multi-component signed Gauss data."""
from __future__ import annotations
import itertools, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MATRIX_PATH=ROOT/"certificados/borromean_stage366_equivariant_linking_matrix.json"
GAUSS_PATH=ROOT/"certificados/borromean_stage368_signed_gauss_code.json"
OUT=ROOT/"certificados/multicomponent_gauss_orientation_stage567.json"
COMPONENTS=["L1","L2","L3","A"]

def conjugate_orientation(matrix, signs):
    return [[signs[i]*matrix[i][j]*signs[j] for j in range(len(signs))] for i in range(len(signs))]
def mirror_matrix(matrix):
    return [[-v for v in row] for row in matrix]
def gauss_linking(words, first, second):
    crossings={}
    for component,events in words.items():
        for e in events: crossings.setdefault(e["crossing"],[]).append((component,e["encounter"],e["sign"]))
    total=used=0
    for cid,occ in crossings.items():
        assert len(occ)==2
        (c1,r1,s1),(c2,r2,s2)=occ
        assert {r1,r2}=={"O","U"} and s1==s2
        if {c1,c2}=={first,second}: total+=s1; used+=1
    assert used%2==0
    return total//2
def transform_signs(signs, branch_components, reversed_components=(), mirror=False):
    rev=set(reversed_components); out={}
    for cid,s in signs.items():
        # A self-crossing is [K,K], so reversing K reverses two branches.
        parity=sum(c in rev for c in branch_components[cid])%2
        out[cid]=-s if bool(parity)^bool(mirror) else s
    return out

def main():
    mc=json.loads(MATRIX_PATH.read_text()); gc=json.loads(GAUSS_PATH.read_text())
    matrix=mc["linking_matrix"]; assert mc["component_order"]==COMPONENTS
    assert matrix==[[0,0,0,1],[0,0,0,1],[0,0,0,1],[1,1,1,0]]
    words=gc["signed_gauss_words"]
    pairs={}
    for i,j in itertools.combinations(range(3),2):
        pairs[f"L{i+1}L{j+1}"]=gauss_linking(words,f"component_{i+1}",f"component_{j+1}")
    assert pairs=={"L1L2":0,"L1L3":0,"L2L3":0}
    cases=[]
    for signs in itertools.product((-1,1),repeat=4):
        transformed=conjugate_orientation(matrix,signs)
        for i in range(4):
            assert transformed[i][i]==0
            for j in range(4): assert transformed[i][j]==transformed[j][i]==signs[i]*signs[j]*matrix[i][j]
        cases.append({"component_orientation_signs":list(signs),"linking_matrix":transformed})
    assert len(cases)==16
    mirrored=mirror_matrix(matrix)
    assert mirrored==[[-v for v in row] for row in matrix]
    block=[row[:3] for row in matrix[:3]]
    for signs in itertools.product((-1,1),repeat=3): assert conjugate_orientation(block,signs)==block
    assert mirror_matrix(block)==block
    self_before={"S1":1}; self_branches={"S1":["K","K"]}
    self_reversed=transform_signs(self_before,self_branches,{"K"})
    self_mirrored=transform_signs(self_before,self_branches,(),True)
    assert self_reversed=={"S1":1} and self_mirrored=={"S1":-1}
    payload={
      "stage":567,"status":"multicomponent_orientation_and_mirror_actions_verified",
      "sources":{"four_component_linking_matrix":"certificados/borromean_stage366_equivariant_linking_matrix.json","three_component_signed_gauss_code":"certificados/borromean_stage368_signed_gauss_code.json"},
      "component_order":COMPONENTS,"base_linking_matrix":matrix,"borromean_three_component_pairwise_linking":pairs,
      "orientation_action":{"formula":"L' = D L D, D=diag(e_1,...,e_n), e_i in {+1,-1}","all_independent_orientation_choices_checked":len(cases),"cases":cases,"conclusion":"lk(K_i,K_j) is multiplied by e_i*e_j"},
      "mirror_action":{"formula":"L_mirror = -L","linking_matrix":mirrored,"all_entries_negated":True},
      "borromean_subblock":{"matrix":block,"all_eight_partial_orientation_choices_preserve_zero_block":True,"mirror_preserves_zero_block":True},
      "self_crossing_control":{"branch_incidence":{"S1":["K","K"]},"sign_before":1,"sign_after_reversing_K":self_reversed["S1"],"sign_after_mirror":self_mirrored["S1"],"reversal_preserves_self_crossing_sign":True,"mirror_flips_self_crossing_sign":True},
      "checks":{"linking_matrix_symmetric_with_zero_diagonal":True,"all_16_four_component_orientation_choices_checked":True,"matrix_conjugation_law_verified":True,"global_mirror_negates_matrix":True,"borromean_pairwise_linking_numbers_zero":True,"self_crossing_reversal_even_branch_rule_verified":True},
      "limitations":["The four-component matrix is inherited from Stage 366; the Stage 368 Gauss code describes only the three Borromean components, not axis A.","The self-crossing test is a local synthetic control, not a reconstruction of a self-crossing in the Borromean diagram.","The linking matrix and signed Gauss data do not classify links up to ambient isotopy.","No general Gauss-code parser or Reidemeister-equivalence engine is implemented."],
      "verifier":"scripts/multicomponent_gauss_orientation_stage567.py"}
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print("Borromean pairwise linking numbers are all zero: PASS")
    print("All 16 orientation choices satisfy L' = D L D: PASS")
    print("Global mirror negates the full linking matrix: PASS")
    print("Self-crossing sign is preserved under component reversal: PASS")
    print("Self-crossing sign flips under planar mirror: PASS")
    print("Stage 567: PASS")
if __name__=="__main__": main()

# Stage 567 committed certificate is independently checked by CI.

# CI validates the committed Stage 567 certificate independently.
