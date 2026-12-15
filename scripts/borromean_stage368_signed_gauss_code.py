#!/usr/bin/env python3
"""Stage 368: derive signed crossing data from the certified local 3D rule."""
import json
from collections import defaultdict, Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GAUSS = json.loads((ROOT / "certificados/borromean_meilhan_gauss_words.json").read_text())
LOCAL = json.loads((ROOT / "certificados/borromean_local_3d_wirtinger_stage294.json").read_text())
ROT = json.loads((ROOT / "certificados/borromean_meilhan_rotation_system.json").read_text())
OUT = ROOT / "certificados/borromean_stage368_signed_gauss_code.json"


def main():
    eps = LOCAL["application"]["conjugation_epsilon"]
    bits = LOCAL["application"]["rotation_bits"]
    crossings = LOCAL["application"]["crossings"]
    assert crossings == ["C1","C2","C3","C4","C5","C6"]
    assert eps == [1,1,1,-1,-1,-1]
    assert bits == [0,0,0,1,1,1]
    assert LOCAL["application"]["selected_mask"] == 56
    assert LOCAL["formula"] == "epsilon = -p*sign(det(t_O,t_U))"
    assert LOCAL["conventions"]["projection_plane"] == "normal p*e_z; p=+1 is the viewer-side normal"

    # Fix the signed crossing convention explicitly as sgn(det(t_over,t_under))
    # in the oriented projection plane, viewed from the reader side (p=+1).
    signs = {cid: -e for cid,e in zip(crossings,eps)}
    assert list(signs.values()) == [-1,-1,-1,1,1,1]

    incidence = {
      "C1": (1,3), "C2": (2,1), "C3": (3,2),
      "C4": (2,1), "C5": (3,2), "C6": (1,3)
    }
    pair_crossings = defaultdict(list)
    for cid,(u,o) in incidence.items():
        pair = tuple(sorted((u,o)))
        pair_crossings[pair].append({"crossing":cid,"sign":signs[cid]})
    pair_sums = {}
    for pair, entries in pair_crossings.items():
        assert len(entries) == 2
        total = sum(x["sign"] for x in entries)
        pair_sums["".join(map(str,pair))] = {
            "crossings": entries, "signed_sum": total, "linking_number": total//2
        }
        assert total == 0

    words = {}
    for comp, events in GAUSS["gauss_words"].items():
        words[comp] = [
            {"crossing":cid, "encounter":kind, "sign":signs[cid]}
            for cid,kind in events
        ]
    occurrence_count = Counter()
    for comp,events in words.items():
        assert len(events) == 4
        for event in events:
            occurrence_count[event["crossing"]] += 1
    assert all(occurrence_count[cid] == 2 for cid in crossings)

    result = {
      "stage":368,
      "status":"oriented_signed_gauss_code_derived_from_local_3d_calibration",
      "source_certificates":{
        "gauss_words":"certificados/borromean_meilhan_gauss_words.json",
        "local_3d_rule":"certificados/borromean_local_3d_wirtinger_stage294.json",
        "rotation_system":"certificados/borromean_meilhan_rotation_system.json"
      },
      "conventions":{
        "projection_normal":"toward reader (p=+1)",
        "crossing_sign":"sign(det(t_over,t_under)) in the oriented projection plane",
        "relation":"crossing_sign = -epsilon, from epsilon = -p*sign(det(t_over,t_under))",
        "note":"This explicitly defined determinant convention is used throughout this certificate; no unlabelled appeal to an external writhe convention is made."
      },
      "rotation_system":{
        "selected_mask":56,
        "bits":bits,
        "mirror_mask":7,
        "justification":"Stage 294 local 3D positive-meridian/Wirtinger calibration selects mask 56 for the reader-side projection."
      },
      "crossing_signs":signs,
      "signed_gauss_words":words,
      "pairwise_checks":pair_sums,
      "checks":{
        "six_crossings_signed":True,
        "each_crossing_occurs_twice":True,
        "each_component_has_four_encounters":True,
        "all_three_pairwise_linking_numbers_zero":True,
        "signs_are_opposite_within_each_component_pair":True,
        "rotation_mask_matches_local_calibration":True
      },
      "limitations":[
        "The certificate signs the six crossings of the three-component Borromean diagram only; it does not add the fixed axis A to the diagram.",
        "No marked ambient isotopy from this diagram to the four-component geometric link or to the eight-tetrahedron triangulation is constructed.",
        "The knot-strand cusp identification remains unresolved.",
        "Signed Gauss data alone do not provide a based four-component string-link presentation or its Magnus expansion."
      ],
      "conclusion":{
        "oriented_three_component_signed_gauss_code_fixed":True,
        "pairwise_linking_consistency_verified":True,
        "four_component_based_link_reconstructed":False,
        "axis_milnor_integer_lifts_computed":False
      },
      "verifier":"scripts/borromean_stage368_signed_gauss_code.py"
    }
    OUT.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print("Local 3D calibration selects sphere rotation mask 56: PASS")
    print("Derived crossing signs are C1-C3 negative, C4-C6 positive: PASS")
    print("Each component-pair signed crossing sum is zero: PASS")
    print("All three pairwise linking numbers are zero: PASS")
    print("No axis or four-component based data are inferred: PASS")


if __name__ == "__main__":
    main()
