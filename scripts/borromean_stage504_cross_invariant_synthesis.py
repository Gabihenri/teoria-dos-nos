#!/usr/bin/env python3
"""Stage 504: cross-check already certified Borromean invariants without recomputing them."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]

def load(name):
    return json.loads((ROOT / "certificados" / name).read_text(encoding="utf-8"))

def main():
    alex = load("borromean_stage455_alexander_polynomial.json")
    milnor = load("borromean_stage497_borromean_braid_identification.json")
    indet = load("borromean_stage367_milnor_indeterminacy_audit.json")
    jones = load("borromean_stage503_classical_invariant_comparison.json")
    b = jones["examples"]["Borromean"]
    unlink = jones["examples"]["three_component_unlink"]
    checks = {
        "alexander_certificate_is_exact": alex["status"] == "verified_exact_multivariable_alexander_calculation",
        "borromean_multivariable_alexander_matches_certified_gcd": alex["multivariable_alexander_polynomial"] == "(x-1)(y-1)(z-1)",
        "borromean_has_three_components": milnor["candidate"]["closure_component_count"] == 3,
        "borromean_pairwise_linkings_vanish": all(v == 0 for v in milnor["candidate"]["pairwise_linking_numbers"].values()),
        "milnor_mu123_is_unit": abs(milnor["milnor_invariant"]["mu_123_under_recorded_orientation_and_meridian_convention"]) == 1,
        "mu123_has_zero_classical_indeterminacy": indet["triple_invariant"]["indeterminacy_gcd"] == 0,
        "axis_triples_have_unit_indeterminacy": all(v["indeterminacy_gcd"] == 1 for v in indet["triples_involving_axis"].values()),
        "borromean_jones_matches_stage502": b["jones_q"] == "-q**3 + 3*q**2 - 2*q + 4 - 2/q + 3/q**2 - 1/q**3",
        "borromean_and_unlink3_jones_differ": b["jones_q"] != unlink["jones_q"],
        "borromean_and_unlink3_have_same_pairwise_linkings": all(v == 0 for v in b["pairwise_linking_numbers"].values()) and all(v == 0 for v in unlink["pairwise_linking_numbers"].values()),
        "jones_not_claimed_complete": any("not a complete invariant" in s for s in jones["interpretation"]),
    }
    assert all(checks.values()), checks
    payload = {
        "stage": 504,
        "status": "cross_certificate_synthesis_passed",
        "inputs": {"multivariable_alexander": 455, "milnor_indeterminacy": 367, "borromean_identification_and_mu123": 497, "classical_jones_comparison": 503},
        "borromean_signature": {
            "components": 3,
            "pairwise_linking_numbers": [0, 0, 0],
            "absolute_mu123": 1,
            "mu123_indeterminacy_gcd": 0,
            "multivariable_alexander_up_to_laurent_unit": "(x-1)(y-1)(z-1)",
            "jones_q": b["jones_q"]
        },
        "three_component_unlink_signature": {
            "components": 3,
            "pairwise_linking_numbers": [0, 0, 0],
            "jones_q": unlink["jones_q"]
        },
        "conclusions": [
            "Pairwise linking numbers do not distinguish the Borromean rings from the three-component unlink.",
            "The integer-valued triple Milnor invariant distinguishes the Borromean sublink from the unlink when the recorded orientation and meridian convention are fixed.",
            "The Jones polynomial also distinguishes these two examples.",
            "The multivariable Alexander calculation supplies an additional algebraic signature, with its Laurent-unit normalization caveat retained.",
            "The classical closed-link Milnor invariant involving the axis has indeterminacy one in the audited triples; no integer lift is inferred."
        ],
        "checks": checks,
        "limitations": [
            "This is a consistency synthesis of prior certificates, not a new computation of Alexander, Jones, or Milnor invariants.",
            "The Alexander polynomial is stated only up to Laurent monomial units under the convention in Stage 455.",
            "The sign of mu123 follows the orientations and basing convention recorded in Stage 497.",
            "No integer-valued Milnor invariant involving the auxiliary axis is claimed.",
            "No invariant listed is asserted to be complete."
        ],
        "verifier": "scripts/borromean_stage504_cross_invariant_synthesis.py"
    }
    out = ROOT / "certificados/borromean_stage504_cross_invariant_synthesis.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    for key, value in checks.items():
        print(f"{key}: {'PASS' if value else 'FAIL'}")
    print("Stage 504: PASS")

if __name__ == "__main__":
    main()
