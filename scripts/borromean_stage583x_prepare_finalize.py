#!/usr/bin/env python3
"""Prepare inputs and reconcile the exact Stage 583-X Van Kampen audit."""
import argparse, json, re, hashlib
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
STAGE582=Path('stage582_artifact/borromean_stage582_s4_conjugated_candidate_filter.json')
STAGE583F=Path('stage583f_artifact/borromean_stage583f_s5_finite_quotient_obstruction.json')
STAGE583A=Path('stage583a_artifact/borromean_stage583a_stallings_basis_audit.json')
STAGE583D=Path('stage583d_artifact/borromean_stage583d_four_cell_van_kampen_audit.json')
INPUT=Path('stage583x_candidates.txt')
PREP=Path('stage583x_prepared.json')
CPP_OUT=Path('stage583x_cpp_results.txt')
OUT=ROOT/'certificados/borromean_stage583x_six_cell_van_kampen_audit.json'

def red(w):
    out=[]
    for x in w:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)
def inv(w): return tuple(-x for x in reversed(w))
def mul(a,b): return red((*a,*b))
def candidate_images(signs,ws):
    return {i:mul(mul(tuple(ws[i-1]),(signs[i-1]*(i%3+1),)),inv(tuple(ws[i-1]))) for i in (1,2,3)}
def load(path): return json.loads(path.read_text())

def prepare():
    s582=load(STAGE582); sF=load(STAGE583F); sA=load(STAGE583A); sD=load(STAGE583D)
    assert s582['stage']==582 and sF['stage']=='583-F' and sA['stage']=='583-A' and sD['stage']=='583-D'
    assert sF['summary']['stage583_S4_survivors_tested']==684
    assert sF['summary']['separated_by_S5']==72 and sF['summary']['not_separated_by_any_S5_homomorphism']==612
    records=[]
    with INPUT.open('w') as f:
        f.write('684\n')
        for k,part in enumerate(s582['per_sign_pattern']):
            signs=tuple(part['signs']); all_ws=part['survivor_generator_conjugators']
            survivor_ids=set(sF['per_sign_pattern'][k]['survivor_candidate_indices_in_stage582'])
            separated_ids={w['candidate_index_in_stage582'] for w in sF['separation_witnesses'] if w['sign_pattern_index']==k}
            auto_ids=set(sA['per_sign_pattern'][k]['automorphism_candidate_indices'])
            assert len(survivor_ids)==204 and len(separated_ids)==24 and not survivor_ids&separated_ids
            assert len(survivor_ids&auto_ids)==198 and len(survivor_ids-auto_ids)==6
            assert len(separated_ids&auto_ids)==0
            for idx in sorted(survivor_ids|separated_ids):
                is_survivor=idx in survivor_ids; is_auto=idx in auto_ids
                images=candidate_images(signs,all_ws[idx])
                records.append({'pattern_index':k,'signs':list(signs),'candidate_index_in_stage582':idx,
                                's5_survivor':is_survivor,'free_group_automorphism':is_auto,
                                'generator_images':{str(i):list(images[i]) for i in (1,2,3)}})
                f.write(f"{k} {idx} {int(is_survivor)} {int(is_auto)} {' '.join(map(str,signs))}\n")
                for i in (1,2,3):
                    w=images[i]; f.write(str(len(w))+' '+' '.join(map(str,w))+'\n')
    assert len(records)==684
    assert sum(r['s5_survivor'] for r in records)==612
    assert sum(r['free_group_automorphism'] for r in records)==594
    assert sum(not r['free_group_automorphism'] for r in records)==90
    payload={'stage':'583-X','candidates':records,
             'stage583d_histograms':[p['membership_mask_histogram'] for p in sD['per_sign_pattern']],
             'source_sha256':{
                'stage582':hashlib.sha256(STAGE582.read_bytes()).hexdigest(),
                'stage583f':hashlib.sha256(STAGE583F.read_bytes()).hexdigest(),
                'stage583a':hashlib.sha256(STAGE583A.read_bytes()).hexdigest(),
                'stage583d':hashlib.sha256(STAGE583D.read_bytes()).hexdigest()},
             'prior_certificate_summary':sD['summary']}
    PREP.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'prepared':len(records),'s5_survivors':612,'s5_separated':72,'F3_automorphisms':594,'non_surjective':90},indent=2))

def finalize():
    prep=load(PREP); lines=CPP_OUT.read_text().splitlines()
    assert lines and lines[0]=='META D2=49279 D3=10889335 cells=222', lines[:1]
    assert len(lines)==685, len(lines)
    pattern=re.compile(r'(\d+) pattern=(\d+) idx=(\d+) survivor=(\d+) auto=(\d+) len=(\d+),(\d+),(\d+) mask4=([01]{3}) mask5=([01]{3}|---) mask6=([01]{3}|---)')
    results={}
    for line in lines[1:]:
        m=pattern.fullmatch(line); assert m,line
        g=list(map(int,m.groups()[:8])); order,k,idx,surv,auto,l1,l2,l3=g
        results[(k,idx)]={'pattern_index':k,'candidate_index_in_stage582':idx,
                          's5_survivor':bool(surv),'free_group_automorphism':bool(auto),
                          'mapped_relator_lengths':[l1,l2,l3],
                          'mask_through_four_cells':m.group(9),
                          'mask_through_five_cells':None if m.group(10)=='---' else m.group(10),
                          'mask_through_six_cells':None if m.group(11)=='---' else m.group(11)}
    assert len(results)==684
    expected_stageD=[{'101':15,'100':183,'000':30},
                     {'010':183,'000':30,'110':15},
                     {'001':183,'000':30,'011':15}]
    per_sign=[]; hard=[]; s5_sep=[]
    for k in range(3):
        recs=[r for (pk,_),r in results.items() if pk==k]
        hist={}
        for r in recs: hist[r['mask_through_four_cells']]=hist.get(r['mask_through_four_cells'],0)+1
        assert hist==expected_stageD[k],(k,hist)
        surv=[r for r in recs if r['s5_survivor']]
        sep=[r for r in recs if not r['s5_survivor']]
        assert len(surv)==204 and len(sep)==24
        assert all(r['mask_through_four_cells']=='000' for r in sep)
        hard_k=[r for r in surv if r['mask_through_four_cells']=='000']
        assert len(hard_k)==6
        assert all(not r['free_group_automorphism'] for r in hard_k)
        assert all(r['mask_through_five_cells']=='000' and r['mask_through_six_cells']=='000' for r in hard_k)
        assert all(r['mask_through_five_cells'] is None and r['mask_through_six_cells'] is None for r in surv if r not in hard_k)
        surv_hist={}
        for r in surv: surv_hist[r['mask_through_four_cells']]=surv_hist.get(r['mask_through_four_cells'],0)+1
        expected_surv=({'100':183,'101':15,'000':6} if k==0 else
                       {'010':183,'110':15,'000':6} if k==1 else
                       {'001':183,'011':15,'000':6})
        assert surv_hist==expected_surv
        hard.extend(hard_k); s5_sep.extend(sep)
        signs=([1,-1,-1] if k==0 else [-1,1,-1] if k==1 else [-1,-1,1])
        per_sign.append({'signs':signs,'complete_S4_survivors':228,'S5_survivors':204,'separated_by_S5':24,
                         'S5_survivor_mask_histogram_through_four_cells':surv_hist,
                         'all_24_S5_separators_mask_000':True,
                         'six_non_surjective_S5_survivors_mask_000_through_six_cells':6})
    assert len(hard)==18 and len(s5_sep)==72
    assert sum(r['free_group_automorphism'] for r in results.values() if r['s5_survivor'])==594
    assert sum(not r['free_group_automorphism'] for r in results.values() if r['s5_survivor'])==18
    assert sum(not r['free_group_automorphism'] for r in results.values() if not r['s5_survivor'])==72
    assert prep['prior_certificate_summary']['candidates_with_all_three_relators_in_bounded_normal_closure']==0
    payload={
      'stage':'583-X','status':'six_cell_bounded_van_kampen_search_completed_no_new_fillings',
      'method':{
        'four_cells':'Exact meet-in-the-middle D2 x D2; D2 contains all reduced products of zero, one or two allowed conjugate relator cells.',
        'five_cells':'Exact split D2 x D3; D3 contains all reduced products of zero through three allowed cells.',
        'six_cells':'Exact split D3 x D3. A length-and-prefix index removes only factors whose free-reduced complement cannot fit within 42 letters; all remaining membership checks use exact packed-word equality.',
        'cell_conjugator_radius':2,'maximum_cells_tested':6,
        'word_encoding':'Reduced words of length at most 42 are encoded injectively by three-bit letter codes in an unsigned 128-bit integer. Overlength complements use an invalid sentinel outside the code space.',
        'prefix_pruning':'For A of length L and target W, |A^-1 W|=L+|W|-2*lcp(A,W). The index uses the necessary lower bound on lcp to preserve completeness of the finite search.'},
      'summary':{
        'complete_S4_survivors_reconciled':684,'separated_by_S5':72,'survived_S5':612,
        'S5_separators_with_no_relator_image_filling_through_four_cells':72,
        'S5_survivors_with_at_least_one_relator_image_filling_through_four_cells':594,
        'S5_survivors_with_exactly_two_relator_images_filling_through_four_cells':45,
        'S5_survivors_with_exactly_one_relator_image_filling_through_four_cells':549,
        'S5_survivors_with_no_relator_image_filling_through_four_cells':18,
        'non_surjective_S5_survivors_tested_through_six_cells':18,
        'hard_survivor_relator_images_tested_through_five_cells':54,
        'hard_survivor_relator_images_tested_through_six_cells':54,
        'hard_survivors_with_any_relator_image_filling_through_five_cells':0,
        'hard_survivors_with_any_relator_image_filling_through_six_cells':0,
        'full_normal_closure_membership_decided':False},
      'per_sign_pattern':per_sign,'hard_survivor_results':hard,
      'S5_separated_candidate_indices':[{'pattern_index':r['pattern_index'],'candidate_index_in_stage582':r['candidate_index_in_stage582'],'mask_through_four_cells':r['mask_through_four_cells']} for r in s5_sep],
      'dictionary_sizes':{'oriented_conjugate_cells':222,'D2_zero_to_two_cells':49279,'D3_zero_to_three_cells':10889335},
      'candidate_source_sha256':prep['source_sha256'],
      'limitations':[
        'The four-cell audit covers all 684 complete-S4 survivors. The five- and six-cell extension is restricted to the 18 S5 survivors whose three relator images all failed the four-cell test.',
        'Cell conjugators remain restricted to reduced words of length at most two.',
        'Failure to find a filling through six cells is not proof of non-membership in the full normal closure.',
        'The 594 S5 survivors with at least one relator-image filling through four cells were not extended to five or six cells in this stage.',
        'No arbitrary automorphism classification, complete peripheral lift, or ambient homeomorphism is established.'],
      'reproducibility':{'preparation_and_audit':'scripts/borromean_stage583x_prepare_finalize.py',
                         'exact_C++_verifier':'scripts/borromean_stage583x_six_cell_van_kampen.cpp',
                         'source_artifacts':['Stage 582','Stage 583-A','Stage 583-D','Stage 583-F']}}
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps(payload['summary'],indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['prepare','finalize']);a=p.parse_args()
    prepare() if a.mode=='prepare' else finalize()
