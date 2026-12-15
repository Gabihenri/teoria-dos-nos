#!/usr/bin/env python3
"""Stage 499: reconcile and independently rerun Stage 487/488 shard audits."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def comparable_counts(certificate_counts):
    counts = dict(certificate_counts)
    # Stage 487's preserved source certificate has this extra derived alias.
    # The independent rerun reports roots_with_strict_improvement only.
    legacy = counts.pop("endpoints_with_strict_improvement", None)
    assert legacy in (None, 0), legacy
    return counts

def main():
    c487 = load(ROOT / "certificados/borromean_stage487_auditoria_independente_integral_stage486_shard0.json")
    c488 = load(ROOT / "certificados/borromean_stage488_auditoria_independente_integral_stage486_shard1.json")
    r487 = load("/tmp/borromean_stage487_recomputed.json")
    r488 = load("/tmp/borromean_stage488_recomputed.json")

    for certificate, rerun in ((c487, r487), (c488, r488)):
        assert certificate["stage"] == rerun["stage"]
        assert comparable_counts(certificate["counts"]) == rerun["counts"], (
            certificate["stage"], "counts"
        )
        for key in ("representative_sha256", "base_profile_without_rotation", "per_root"):
            assert certificate[key] == rerun[key], (certificate["stage"], key)
        assert all(not item["strict_improvement"] for item in certificate["per_root"])
        assert certificate["counts"]["roots_with_strict_improvement"] == 0

    assert c487["counts"]["candidate_cut_comparisons"] == 116864
    assert c487["counts"]["candidate_cut_comparisons"] == c487["counts"]["distinct_cyclic_rotations_profiled"]
    assert c487["endpoint_candidate_cut_comparisons"] == 116684
    assert c487["baseline_root_cut_comparisons"] == 180
    assert c487["endpoint_candidate_cut_comparisons"] + c487["baseline_root_cut_comparisons"] == c487["counts"]["candidate_cut_comparisons"]
    assert c487["comparison_accounting"]["total_comparisons_in_independent_reproduction"] == 116864
    assert c488["counts"]["candidate_cut_comparisons"] == 119752
    assert c488["counts"]["candidate_cut_comparisons"] == c488["counts"]["distinct_cyclic_rotations_profiled"]
    assert c487["counts"]["shard_roots"] == c488["counts"]["shard_roots"] == 8
    assert c487["counts"]["distinct_braid_elements"] == c488["counts"]["distinct_braid_elements"] == 469
    print("Stage 499 PASS: Stage 487/488 certificates match independent source reruns; Stage 487 cut accounting reconciled.")

if __name__ == "__main__":
    main()
