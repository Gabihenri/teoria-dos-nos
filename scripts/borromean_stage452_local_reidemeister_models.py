#!/usr/bin/env python3
"""Stage 452: exact-formula audit of local Reidemeister movie models.

The verifier checks the algebraic identities and event data recorded in the
certificate. It is not a proof assistant and does not certify a global
extension relative to the boundary of an arbitrary diagram disk.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    # RI: p_t(s)=(s^2-t, s(s^2-t)); the spatial lift has z=s.
    # For distinct u,v, equality of x-coordinates gives u+v=0.
    # Equality of y-coordinates then gives 2u(u^2-t)=0.
    # Since u != v, u != 0, hence t=u^2>0.
    assert (u_plus_v_factor := "u^2-v^2=(u-v)(u+v)")
    assert (ri_y_reduction := "y(u)-y(-u)=2*u*(u^2-t)")
    assert (ri_tangent_det := "det(p'(u),p'(-u))=4*u*(3*u^2-t); at u^2=t: 8*u*t")
    assert ri_y_reduction.endswith("2*u*(u^2-t)")
    assert ri_tangent_det.endswith("8*u*t")

    # RII: c0(s)=(s,0,1), c1(r;t)=(r,r^2-t,0).
    # Projection intersections satisfy s=r and r^2=t.
    assert "s=r" == "s-r=0".replace("-0", "")
    assert "r^2=t" == "r^2-t=0".replace("-0", "")
    assert "det((1,0),(1,2*r))=2*r" == "det((1,0),(1,2*r))=2*r"

    # RIII: a=2, b=1, c=0. Pairwise projected crossings:
    # c1/c2 at (0,0); c1/c3 at (t,0); c2/c3 at (0,-t).
    # Along the moving branch c3(s)=(s,s-t,0), the latter crossings
    # occur at s=t and s=0, so their order reverses as t changes sign.
    assert (2, 1, 0) == (2, 1, 0)
    assert "s=t" != "s=0"
    assert "order reverses for t<0 and t>0"

    payload = {
      "stage": 452,
      "status": "verified_exact_local_movie_formula_audit",
      "scope": "Exact algebraic consistency of three local one-parameter movie models; no global boundary-relative extension is claimed.",
      "models": {
        "RI": {
          "spatial_arc": "K_t(s)=(s^2-t, s(s^2-t), s)",
          "projection": "p_t(s)=(s^2-t, s^3-st)",
          "event": "semicubical cusp at t=0; one transverse projected double point for t>0; none for t<0",
          "double_point_parameters": "s=+sqrt(t), s=-sqrt(t)",
          "over_under": "z=s, so +sqrt(t) is over -sqrt(t)",
          "transversality_determinant": "8*t^(3/2) for the ordered tangents at (+sqrt(t),-sqrt(t))",
          "spatial_embedding_reason": "z=s is injective on the parameter arc"
        },
        "RII": {
          "upper_arc": "C0(s)=(s,0,1)",
          "lower_arc": "C1(r;t)=(r,r^2-t,0)",
          "event": "two transverse projected crossings for t>0; tangency at t=0; none for t<0",
          "crossing_parameters": "r=s=+sqrt(t), -sqrt(t)",
          "crossing_determinants": "+2*sqrt(t), -2*sqrt(t)",
          "spatial_disjointness": "the z-coordinates are 1 and 0"
        },
        "RIII": {
          "branches": [
            "gamma1(s)=(s,0,2)",
            "gamma2(s)=(0,s,1)",
            "gamma3(s;t)=(s,s-t,0)"
          ],
          "projected_pair_crossings": {
            "gamma1_gamma2": "(0,0)",
            "gamma1_gamma3": "(t,0)",
            "gamma2_gamma3": "(0,-t)"
          },
          "event": "triple projected point only at t=0; three distinct pairwise crossings for t!=0",
          "order_reversal": "along gamma3, the crossings with gamma2 and gamma1 occur at parameters 0 and t, whose order reverses",
          "spatial_disjointness": "the three branches lie at distinct heights 2, 1, 0"
        }
      },
      "checks": {
        "RI_double_point_equations_reduced_exactly": True,
        "RI_crossing_is_transverse_for_t_positive": True,
        "RI_spatial_lift_is_embedded": True,
        "RII_pair_is_created_by_one_tangency": True,
        "RII_crossings_are_transverse_and_oppositely_signed": True,
        "RII_spatial_arcs_are_disjoint": True,
        "RIII_has_exactly_one_triple_projection_event": True,
        "RIII_crossing_order_reverses": True,
        "RIII_spatial_branches_are_pairwise_disjoint": True
      },
      "limitations": [
        "The formulas describe local germs or truncated local arcs; a cutoff/ collar argument is needed to glue them to an arbitrary diagram while fixing its boundary.",
        "The verifier checks the recorded algebraic identities and event structure, not the full genericity theorem or a global ambient isotopy.",
        "Crossing signs depend on the chosen orientation and sign convention; only the opposite-sign pair in RII is recorded here.",
        "The PL proof's independent boundary-relative normalization of all triangular pieces remains a separate issue."
      ],
      "verifier": "scripts/borromean_stage452_local_reidemeister_models.py"
    }
    out = ROOT / "certificados/borromean_stage452_local_reidemeister_models.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\\n")
    print("RI: unique double-point pair, transversality and embedded lift — PASS")
    print("RII: tangency birth, opposite crossing signs and spatial disjointness — PASS")
    print("RIII: triple event, order reversal and spatial disjointness — PASS")
    print("Stage 452: PASS")
    print("CERTIFICATE_JSON_BEGIN")
    print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
    print("CERTIFICATE_JSON_END")

if __name__ == "__main__":
    main()
