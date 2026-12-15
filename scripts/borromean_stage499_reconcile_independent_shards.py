#!/usr/bin/env python3
"""Stage 499: reconcile and independently rerun Stage 487/488 shard audits."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(p): return json.loads(Path(p).read_text(encoding="utf-8"))
def main():
    c487=load(ROOT/"certificados/borromean_stage487_auditoria_independente_integral_stage486_shard0.json")
    c488=load(ROOT/"certificados/borromean_stage488_auditoria_independente_integral_stage486_shard1.json")
    r487=load("/tmp/borromean_stage487_recomputed.json")
    r488=load("/tmp/borromean_stage488_recomputed.json")
    for c,r in ((c487,r487),(c488,r488)):
        assert c["stage"]==r["stage"]
        for key in ("counts","representative_sha256","base_profile_without_rotation","per_root"):
            assert c[key]==r[key], (c["stage"],key)
        assert all(not x["strict_improvement"] for x in c["per_root"])
        assert c["counts"]["roots_with_strict_improvement"]==0
    assert c487["counts"]["candidate_cut_comparisons"]==116864
    assert c487["counts"]["candidate_cut_comparisons"]==c487["counts"]["distinct_cyclic_rotations_profiled"]
    assert c487["endpoint_candidate_cut_comparisons"]==116684
    assert c487["baseline_root_cut_comparisons"]==180
    assert c487["endpoint_candidate_cut_comparisons"]+c487["baseline_root_cut_comparisons"]==c487["counts"]["candidate_cut_comparisons"]
    assert c487["comparison_accounting"]["total_comparisons_in_independent_reproduction"]==116864
    assert c488["counts"]["candidate_cut_comparisons"]==119752
    assert c488["counts"]["candidate_cut_comparisons"]==c488["counts"]["distinct_cyclic_rotations_profiled"]
    assert c487["counts"]["shard_roots"]==c488["counts"]["shard_roots"]==8
    assert c487["counts"]["distinct_braid_elements"]==c488["counts"]["distinct_braid_elements"]==469
    print("Stage 499 PASS: Stage 487/488 certificates match independent source reruns; Stage 487 cut accounting reconciled.")
if __name__=="__main__": main()
