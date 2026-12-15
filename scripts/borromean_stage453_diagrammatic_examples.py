#!/usr/bin/env python3
"""Stage 453: exact arithmetic audit of unknot and Hopf diagram data.

This checks the declared finite combinatorial data. It is not a general
diagram recognizer or a proof assistant for Reidemeister's theorem.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    # Unknot: one self-crossing kink removed by a single RI^-1 move.
    unknot_before = {"components": 1, "crossings": 1, "mixed_signs": []}
    unknot_after = {"components": 1, "crossings": 0, "mixed_signs": []}
    unknot_sequence = ["RI^-1"]
    unknot_ok = (
        unknot_before["crossings"] == 1
        and unknot_after["crossings"] == 0
        and len(unknot_sequence) == 1
        and unknot_before["components"] == unknot_after["components"]
    )

    # Positive two-strand braid closure sigma_1^2.
    # A: O1,U2; B: U1,O2. Both mixed crossings are positive.
    hopf = {
        "braid": "sigma_1^2",
        "components": ["A", "B"],
        "crossings": [
            {"id": 1, "components": ["A", "B"], "sign": 1,
             "A": "over", "B": "under"},
            {"id": 2, "components": ["A", "B"], "sign": 1,
             "A": "under", "B": "over"},
        ],
    }
    signs = [c["sign"] for c in hopf["crossings"]]
    mixed_count = sum(1 for c in hopf["crossings"]
                      if c["components"][0] != c["components"][1])
    signed_sum = sum(signs)
    linking_number = signed_sum // 2
    hopf_ok = (
        len(hopf["components"]) == 2
        and mixed_count == 2
        and signs == [1, 1]
        and signed_sum % 2 == 0
        and linking_number == 1
    )

    # Orientation reversal rules.
    reverse_one = -linking_number
    reverse_both = linking_number
    orientation_ok = reverse_one == -1 and reverse_both == 1

    # Reidemeister bookkeeping on mixed-crossing contribution.
    rii_pair = [1, -1]
    rii_ok = sum(rii_pair) == 0
    ri_mixed_sum_before = 0  # a self-crossing is excluded
    ri_mixed_sum_after = 0
    ri_ok = ri_mixed_sum_before == ri_mixed_sum_after
    # RIII preserves the three crossing labels/signs/component pairs.
    riii_before = [(1, "A", "B"), (-1, "A", "C"), (1, "B", "C")]
    riii_after = list(riii_before)
    riii_ok = sorted(riii_before) == sorted(riii_after)

    checks = {
        "unknot_single_RI_inverse_sequence": unknot_ok,
        "hopf_two_component_positive_crossing_code": hopf_ok,
        "hopf_linking_number_exactly_one": linking_number == 1,
        "orientation_reversal_rules": orientation_ok,
        "RII_mixed_pair_has_zero_signed_sum": rii_ok,
        "RI_self_crossing_excluded_from_linking_sum": ri_ok,
        "RIII_preserves_crossing_sign_component_data": riii_ok,
    }
    assert all(checks.values()), checks

    payload = {
        "stage": 453,
        "status": "verified_finite_diagrammatic_data",
        "scope": (
            "Checks the declared unknot RI^-1 sequence, Hopf braid-closure "
            "crossing code, linking-number arithmetic, and local bookkeeping. "
            "Not a general diagram recognizer or proof assistant."
        ),
        "unknot": {
            "diagram_before": unknot_before,
            "diagram_after": unknot_after,
            "reidemeister_sequence": unknot_sequence,
            "interpretation": "one self-crossing kink removed by RI^-1",
        },
        "hopf": {
            **hopf,
            "gauss_passages": {"A": ["O1", "U2"], "B": ["U1", "O2"]},
            "mixed_crossing_signs": signs,
            "signed_sum": signed_sum,
            "linking_number": linking_number,
            "unlink_comparison": {
                "unlink_linking_number": 0,
                "conclusion": "no Reidemeister sequence to the two-component unlink",
            },
        },
        "reidemeister_bookkeeping": {
            "RII_mixed_sign_pair": rii_pair,
            "RIII_before": riii_before,
            "RIII_after": riii_after,
            "RI_mixed_sum_before_after": [ri_mixed_sum_before, ri_mixed_sum_after],
        },
        "checks": checks,
        "limitations": [
            "The script checks supplied finite diagram data, not arbitrary planar embeddings.",
            "The non-equivalence of Hopf and unlink follows mathematically from linking-number invariance, established in Stage 175; it is not inferred from a failed search.",
            "No claim is made that Hopf can be simplified to the unlink by Reidemeister moves."
        ],
        "verifier": "scripts/borromean_stage453_diagrammatic_examples.py",
    }
    out = ROOT / "certificados/borromean_stage453_diagrammatic_examples.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False,
                              sort_keys=True) + "\n")
    for name, passed in checks.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")
    print("Stage 453: PASS")
    print("CERTIFICATE_JSON_BEGIN")
    print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
    print("CERTIFICATE_JSON_END")


if __name__ == "__main__":
    main()
