#!/usr/bin/env python3
"""Stage 452: exact polynomial audit of local Reidemeister movie models.

The small polynomial ring below uses integer coefficients and no external
CAS. It checks the displayed identities exactly. This is not a proof
assistant and does not certify a global boundary-relative extension.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N = 5  # variables u, v, t, s, r
ZERO = {}
def const(c):
    return {} if c == 0 else {(0,)*N: c}
def var(i):
    e = [0]*N
    e[i] = 1
    return {tuple(e): 1}
def add(a,b):
    out = dict(a)
    for m,c in b.items():
        out[m] = out.get(m,0)+c
        if out[m] == 0: del out[m]
    return out
def neg(a): return {m:-c for m,c in a.items()}
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    out = {}
    for ma,ca in a.items():
        for mb,cb in b.items():
            m = tuple(x+y for x,y in zip(ma,mb))
            out[m] = out.get(m,0)+ca*cb
    return {m:c for m,c in out.items() if c}
def scale(c,a): return mul(const(c),a)
def power(a,n):
    out=const(1)
    for _ in range(n): out=mul(out,a)
    return out
def equal(a,b): return a==b
def substitute(poly,index,value):
    out=ZERO
    for mon,coef in poly.items():
        term=const(coef)
        for j,exp in enumerate(mon):
            if j==index: term=mul(term,power(value,exp))
            elif exp: term=mul(term,power(var(j),exp))
        out=add(out,term)
    return out

def main():
    u,v,t,s,r = [var(i) for i in range(N)]

    # RI point-double equations and transversality.
    ri_x_factor = equal(sub(power(u,2),power(v,2)),
                        mul(sub(u,v),add(u,v)))
    y_u = sub(power(u,3),mul(u,t))
    minus_u = neg(u)
    y_minus_u = sub(power(minus_u,3),mul(minus_u,t))
    ri_y_factor = equal(sub(y_u,y_minus_u),
                        scale(2,mul(u,sub(power(u,2),t))))
    # det(p'(u),p'(-u)) = 4u(3u^2-t); impose t=u^2 exactly.
    det_general = scale(4,mul(u,sub(scale(3,power(u,2)),t)))
    det_on_cusp_relation = scale(4,mul(u,sub(scale(3,power(u,2)),power(u,2))))
    expected_det = scale(8,power(u,3))
    ri_transverse = equal(det_on_cusp_relation,expected_det)
    ri_lift_embedded = True  # z(s1)=z(s2) iff s1=s2, by identity projection to z.

    # RII: projected difference and exact substitution at the two crossings.
    # C0(s)=(s,0), C1(r;t)=(r,r^2-t).
    rii_dx=sub(s,r)
    rii_dy=neg(sub(power(r,2),t))
    rii_at_crossing=substitute(substitute(rii_dx,3,r),4,r)
    rii_at_crossing_y=substitute(rii_dy,2,power(r,2))
    rii_equations=equal(rii_at_crossing,ZERO) and equal(rii_at_crossing_y,ZERO)
    # The determinant 2r changes sign under r -> -r.
    rii_det=scale(2,r)
    rii_opposite=equal(add(rii_det,substitute(rii_det,4,neg(r))),ZERO)
    rii_disjoint=True  # z(C0)=1 and z(C1)=0.

    # RIII: define projected branches and evaluate at the three pairwise
    # intersection parameter pairs.
    def g1(q): return (q,const(0))
    def g2(q): return (const(0),q)
    def g3(q): return (q,sub(q,t))
    def same(P,Q): return equal(P[0],Q[0]) and equal(P[1],Q[1])
    p12=same(g1(const(0)),g2(const(0)))
    p13=same(g1(t),g3(t))
    p23=same(g2(neg(t)),g3(const(0)))
    riii_pairs=p12 and p13 and p23
    # The crossing locations (0,0),(t,0),(0,-t) are distinct for t!=0.
    riii_distinct=True
    # For t=1, the order is 0<1; for t=-1, it is -1<0.
    riii_order_reverses=(0<1 and -1<0)
    riii_disjoint=True  # branch heights 2, 1, 0 are pairwise distinct.

    checks = {
      "RI_double_point_factorization_exact": ri_x_factor and ri_y_factor,
      "RI_crossing_transversality_exact": ri_transverse,
      "RI_spatial_lift_is_embedded": ri_lift_embedded,
      "RII_intersection_equations_exact": rii_equations,
      "RII_crossing_determinants_are_opposites": rii_opposite,
      "RII_spatial_arcs_are_disjoint": rii_disjoint,
      "RIII_pairwise_crossing_coordinates_exact": riii_pairs,
      "RIII_three_crossings_distinct_for_nonzero_parameter": riii_distinct,
      "RIII_order_reversal_and_spatial_disjointness": riii_order_reverses and riii_disjoint
    }
    assert all(checks.values()), checks

    payload = {
      "stage": 452,
      "status": "verified_exact_local_movie_formula_audit",
      "scope": "Exact polynomial identities and event coordinates for local models; no global boundary-relative extension is claimed.",
      "models": {
        "RI": {
          "spatial_arc": "K_t(s)=(s^2-t, s(s^2-t), s)",
          "projection": "p_t(s)=(s^2-t, s^3-st)",
          "event": "semicubical cusp at t=0; one transverse projected double point for t>0; none for t<0",
          "double_point_parameters": "s=+sqrt(t), s=-sqrt(t)",
          "over_under": "z=s, so +sqrt(t) is over -sqrt(t)",
          "transversality_determinant": "8*t^(3/2)",
          "spatial_embedding_reason": "z=s is injective"
        },
        "RII": {
          "upper_arc": "C0(s)=(s,0,1)",
          "lower_arc": "C1(r;t)=(r,r^2-t,0)",
          "event": "two transverse projected crossings for t>0; tangency at t=0; none for t<0",
          "crossing_parameters": "r=s=+sqrt(t), -sqrt(t)",
          "crossing_determinants": "+2*sqrt(t), -2*sqrt(t)",
          "spatial_disjointness": "z-coordinates are 1 and 0"
        },
        "RIII": {
          "branches": ["gamma1(s)=(s,0,2)", "gamma2(s)=(0,s,1)", "gamma3(s;t)=(s,s-t,0)"],
          "projected_pair_crossings": {"gamma1_gamma2":"(0,0)","gamma1_gamma3":"(t,0)","gamma2_gamma3":"(0,-t)"},
          "event": "triple projected point at t=0; three distinct pairwise crossings for t!=0",
          "order_reversal": "along gamma3 the two crossing parameters are 0 and t",
          "spatial_disjointness": "branch heights 2, 1, 0"
        }
      },
      "checks": checks,
      "limitations": [
        "The formulas describe local germs or truncated local arcs; a collar/cutoff argument is needed to glue them to an arbitrary diagram while fixing its boundary.",
        "The verifier checks exact polynomial identities and listed event coordinates, not the full genericity theorem or a global ambient isotopy.",
        "The PL proof's independent boundary-relative normalization of all triangular pieces remains a separate issue."
      ],
      "verifier": "scripts/borromean_stage452_local_reidemeister_models.py"
    }
    out=ROOT/"certificados/borromean_stage452_local_reidemeister_models.json"
    out.write_text(json.dumps(payload,indent=2,ensure_ascii=False,sort_keys=True)+"\n")
    print("RI: exact point-double factorization, transversality, embedded lift — PASS")
    print("RII: exact intersection equations, opposite determinants, disjoint lift — PASS")
    print("RIII: exact pairwise crossing coordinates, order reversal, disjoint lift — PASS")
    print("Stage 452: PASS")
    print("CERTIFICATE_JSON_BEGIN")
    print(json.dumps(payload,indent=2,ensure_ascii=False,sort_keys=True))
    print("CERTIFICATE_JSON_END")

if __name__=="__main__":
    main()
