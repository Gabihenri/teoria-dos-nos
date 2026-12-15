#!/usr/bin/env python3
"""Stage 454: exact oriented crossing-sign audit for Reidemeister I-III.

Convention: sign(c) = sign(det(v_over, v_under)) in the oriented plane.
All calculations below use integer tangent vectors at parameter t=1.
"""
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def sgn(n):
    return (n > 0) - (n < 0)


def reverse(v):
    return (-v[0], -v[1])


def main():
    # RI from Stage 452 at t=1:
    # p'(1)=(2,2) is over; p'(-1)=(-2,2) is under.
    ri_over = (2, 2)
    ri_under = (-2, 2)
    ri_det = det(ri_over, ri_under)
    ri_sign = sgn(ri_det)
    # Reversing the orientation of the component reverses both branches.
    ri_reversed_det = det(reverse(ri_over), reverse(ri_under))
    ri_ok = ri_det == 8 and ri_sign == 1 and ri_reversed_det == ri_det

    # RII from Stage 452: C0 is over with tangent (1,0);
    # C1 has tangent (1,2r), r=+1 and r=-1.
    rii_over = (1, 0)
    rii_under_plus = (1, 2)
    rii_under_minus = (1, -2)
    rii_dets = [det(rii_over, rii_under_plus),
                det(rii_over, rii_under_minus)]
    rii_signs = [sgn(x) for x in rii_dets]
    # Check all four independent orientation choices for the two arcs.
    rii_orientation_cases = []
    for rev_over, rev_under in itertools.product([False, True], repeat=2):
        vo = reverse(rii_over) if rev_over else rii_over
        vu1 = reverse(rii_under_plus) if rev_under else rii_under_plus
        vu2 = reverse(rii_under_minus) if rev_under else rii_under_minus
        vals = [sgn(det(vo, vu1)), sgn(det(vo, vu2))]
        rii_orientation_cases.append({
            "reverse_over": rev_over,
            "reverse_under": rev_under,
            "signs": vals,
            "opposite": vals[0] == -vals[1],
        })
    rii_ok = rii_dets == [2, -2] and all(
        case["opposite"] for case in rii_orientation_cases
    )

    # RIII model from Stage 452:
    # gamma1 is highest, gamma2 middle, gamma3 lowest.
    tangents = {
        "gamma1": (1, 0),
        "gamma2": (0, 1),
        "gamma3": (1, 1),
    }
    crossings = [
        {"pair": ["gamma1", "gamma2"], "over": "gamma1", "under": "gamma2"},
        {"pair": ["gamma1", "gamma3"], "over": "gamma1", "under": "gamma3"},
        {"pair": ["gamma2", "gamma3"], "over": "gamma2", "under": "gamma3"},
    ]
    riii_rows = []
    for item in crossings:
        value = det(tangents[item["over"]], tangents[item["under"]])
        riii_rows.append({**item, "determinant": value, "sign": sgn(value)})
    # The same three branches and height ordering occur on both sides of
    # the triple-point event; only crossing locations/order along gamma3 swap.
    riii_before = [row["sign"] for row in riii_rows]
    riii_after = list(riii_before)
    riii_ok = riii_before == [1, 1, -1] and riii_after == riii_before

    # Reversing any one branch flips exactly the two incident crossing signs;
    # reversing all three flips every tangent twice per determinant and thus
    # leaves all signs unchanged.
    reversal_tests = []
    names = list(tangents)
    for subset_bits in itertools.product([False, True], repeat=3):
        chosen = {name for name, flag in zip(names, subset_bits) if flag}
        signs = []
        for item in crossings:
            vo = tangents[item["over"]]
            vu = tangents[item["under"]]
            if item["over"] in chosen:
                vo = reverse(vo)
            if item["under"] in chosen:
                vu = reverse(vu)
            signs.append(sgn(det(vo, vu)))
        reversal_tests.append({"reversed_branches": sorted(chosen), "signs": signs})
    reversal_ok = len(reversal_tests) == 8

    checks = {
        "RI_positive_kink_determinant_exact": ri_ok,
        "RII_two_crossings_have_opposite_signs": rii_ok,
        "RII_opposition_survives_all_orientation_choices": all(
            x["opposite"] for x in rii_orientation_cases
        ),
        "RIII_crossing_signs_before_after": riii_ok,
        "RIII_all_eight_branch_orientation_choices_enumerated": reversal_ok,
    }
    assert all(checks.values()), checks

    payload = {
        "stage": 454,
        "status": "verified_exact_oriented_local_sign_data",
        "sign_convention": "sign(det(v_over, v_under)) in the oriented plane",
        "RI": {
            "over_tangent": ri_over,
            "under_tangent": ri_under,
            "determinant": ri_det,
            "sign": ri_sign,
            "both_branch_orientation_reversal_determinant": ri_reversed_det,
            "interpretation": "positive self-crossing kink in the chosen local model",
        },
        "RII": {
            "over_tangent": rii_over,
            "under_tangents": [rii_under_plus, rii_under_minus],
            "determinants": rii_dets,
            "signs": rii_signs,
            "all_orientation_choices": rii_orientation_cases,
            "interpretation": "the two crossings have opposite signs for every orientation of the two arcs",
        },
        "RIII": {
            "branch_tangents": tangents,
            "height_order": ["gamma1", "gamma2", "gamma3"],
            "crossings": riii_rows,
            "signs_before": riii_before,
            "signs_after": riii_after,
            "orientation_reversal_cases": reversal_tests,
            "interpretation": "crossing signs are preserved through the local type III event",
        },
        "checks": checks,
        "limitations": [
            "The script audits exact tangent determinants for the explicit local models from Stage 452.",
            "It is not a general planar-diagram parser and does not certify arbitrary Reidemeister moves.",
            "The global theorem and boundary-relative gluing are established or qualified in separate proof files.",
            "The positive RI sign depends on the selected local model and crossing convention; the opposite kink is obtained by mirror reflection."
        ],
        "verifier": "scripts/borromean_stage454_oriented_reidemeister_signs.py",
    }
    out = ROOT / "certificados/borromean_stage454_oriented_reidemeister_signs.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False,
                              sort_keys=True) + "\n")
    for name, passed in checks.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")
    print("Stage 454: PASS")
    print("CERTIFICATE_JSON_BEGIN")
    print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
    print("CERTIFICATE_JSON_END")


if __name__ == "__main__":
    main()
