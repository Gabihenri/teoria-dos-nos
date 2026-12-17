#!/usr/bin/env python3
"""Conditional exact-arithmetic audit of the residual-twist degree objection.

The recurrence below is treated as an INPUT HYPOTHESIS. This program does not
derive it from a knot diagram and does not certify that its family is the
residual cube Q_rho in Carmi--Cohen.
"""
from __future__ import annotations

from typing import Dict, Tuple

PolyX = Dict[int, int]
PolyP = Dict[int, int]
VectorP = Tuple[PolyP, PolyP]


def clean(poly: Dict[int, int]) -> Dict[int, int]:
    return {k: v for k, v in poly.items() if v}


def add_x(a: PolyX, b: PolyX, scale: int = 1) -> PolyX:
    out = dict(a)
    for degree, coefficient in b.items():
        out[degree] = out.get(degree, 0) + scale * coefficient
    return clean(out)


def shift_x(poly: PolyX, amount: int, scale: int = 1) -> PolyX:
    return clean({degree + amount: scale * coefficient
                  for degree, coefficient in poly.items()})


def multiply_x(a: PolyX, b: PolyX) -> PolyX:
    out: PolyX = {}
    for da, ca in a.items():
        for db, cb in b.items():
            degree = da + db
            out[degree] = out.get(degree, 0) + ca * cb
    return clean(out)

def seed_smoothing_polynomial() -> PolyX:
    return {1: -1, 5: -1}

def skein_defect() -> PolyX:
    return multiply_x({1: 1, -1: -1}, seed_smoothing_polynomial())

def verify_seed_skein_identity() -> bool:
    lhs = add_x(shift_x({2: 1, 6: 1, 8: -1}, -2), {2: -1})
    return lhs == skein_defect()

def p_squared_times(poly: PolyX) -> PolyX:
    """Multiply by p^2=(x-x^-1)^2; the supplied residuals have min exponent >=2."""
    result = add_x(shift_x(poly, 2), shift_x(poly, 0), scale=-2)
    return add_x(result, shift_x(poly, -2))

def anchored_growth_defect() -> PolyX:
    """D=x^4-1+p*x^2*H for the actual unknot-anchored twist recurrence."""
    px2h = shift_x(skein_defect(), 2)
    return add_x(add_x({4: 1}, {0: -1}), px2h)

def anchored_growth_defect_factorization() -> PolyX:
    """Expand (x^2-1)(1-x^6), the exact factorization of D."""
    return multiply_x({2: 1, 0: -1}, {0: 1, 6: -1})

def geometric_sum_x4(m: int) -> PolyX:
    """Return 1+x^4+...+x^(4(m-1)); the empty sum is zero."""
    if m < 0:
        raise ValueError('m must be nonnegative')
    return {4 * j: 1 for j in range(m)}

def anchored_residual_closed_form(m: int) -> PolyX:
    """Exact polynomial form R_m=1+D*(1+x^4+...+x^(4(m-1)))."""
    return add_x({0: 1}, multiply_x(anchored_growth_defect(), geometric_sum_x4(m)))

def anchored_residual_difference(m: int) -> PolyX:
    """Return R_(m+1)-R_m = D*x^(4m)."""
    if m < 0:
        raise ValueError('m must be nonnegative')
    return shift_x(anchored_growth_defect(), 4 * m)

def locked_state_difference(m: int) -> PolyX:
    """Return T_(m+1)-T_m=-p^2*D*x^(4m) for T_m=C-p^2 R_m."""
    return shift_x(p_squared_times(anchored_growth_defect()), 4 * m, scale=-1)

def verify_anchored_operator_difference(m: int) -> bool:
    if m < 0:
        raise ValueError('m must be nonnegative')
    r_m = anchored_residual_closed_form(m)
    r_next = anchored_residual_closed_form(m + 1)
    observed = add_x(r_next, r_m, scale=-1)
    return observed == anchored_residual_difference(m)

def verify_locked_operator_difference(m: int) -> bool:
    if m < 0:
        raise ValueError('m must be nonnegative')
    observed = add_x(locked_state_growth_parameter(m + 1),
                     locked_state_growth_parameter(m), scale=-1)
    return observed == locked_state_difference(m)
def anchored_residual_polynomial(m: int) -> PolyX:
    """R_m for m>=0, with R_0=1 and R_(m+1)=x^4 R_m+p*x^2*H."""
    if m < 0:
        raise ValueError('m must be nonnegative')
    value: PolyX = {0: 1}
    forcing = shift_x(skein_defect(), 2)
    for _ in range(m):
        value = add_x(shift_x(value, 4), forcing)
    return value

def locked_state_growth_parameter(m: int) -> PolyX:
    """Return -p^2 R_m for every m>=0, including the unknot anchor R_0=1."""
    if m < 0:
        raise ValueError('m must be nonnegative')
    return shift_x(p_squared_times(anchored_residual_closed_form(m)), 0, scale=-1)


def locked_state_growth_term(length: int) -> PolyX:
    """Return -p^2 R_m, where the residual block has odd length L=2m-1."""
    if length < 1 or length % 2 == 0:
        raise ValueError('length must be a positive odd integer')
    return locked_state_growth_parameter((length + 1) // 2)

def locked_state_growth_audit(length: int, direct_combination_cap: int = 18) -> dict:
    growth = locked_state_growth_term(length)
    jvp = jvp_coefficients(growth)
    degree = max(jvp, default=-1)
    leading = jvp.get(degree, (0, 0))
    return {
        'length': length,
        'twist_parameter_m': (length + 1) // 2,
        'growth_term': growth,
        'jvp_degree': degree,
        'leading_jvp_vector': leading,
        'direct_combination_cap': direct_combination_cap,
        'cannot_be_cancelled_by_direct_combination': degree > direct_combination_cap and leading != (0, 0),
    }
def verify_residual_skein_identity(length: int) -> bool:
    if length < 3 or length % 2 == 0:
        raise ValueError('length must be an odd integer at least 3')
    current = residual_jones_polynomial(length)
    previous = residual_jones_polynomial(length - 2)
    lhs = add_x(shift_x(current, -2), shift_x(previous, 2), scale=-1)
    return lhs == skein_defect()
def residual_jones_polynomial(length: int) -> PolyX:
    """Return V_L from V_1 and V_L=x^4 V_{L-2}+C for odd L."""
    if length < 1 or length % 2 == 0:
        raise ValueError("length must be a positive odd integer")
    value = {2: 1, 6: 1, 8: -1}
    correction = {2: 1, 4: -1, 6: 1, 8: -1}
    for _ in range(3, length + 1, 2):
        value = add_x(shift_x(value, 4), correction)
    return value


def add_p(a: PolyP, b: PolyP, scale: int = 1) -> PolyP:
    out = dict(a)
    for degree, coefficient in b.items():
        out[degree] = out.get(degree, 0) + scale * coefficient
    return clean(out)


def shift_p(poly: PolyP, amount: int = 1) -> PolyP:
    return {degree + amount: coefficient for degree, coefficient in poly.items()}


def x_power_in_jvp_basis(exponent: int) -> VectorP:
    """Expand x^n=A_n(p)+B_n(p)x using x^2=p*x+1."""
    if exponent < 0:
        raise ValueError("this verifier currently accepts nonnegative x powers")
    a0, b0 = {0: 1}, {}
    if exponent == 0:
        return a0, b0
    a1, b1 = {}, {0: 1}
    if exponent == 1:
        return a1, b1
    for _ in range(2, exponent + 1):
        # x^n = p*x^(n-1) + x^(n-2)
        a2 = add_p(shift_p(a1), a0)
        b2 = add_p(shift_p(b1), b0)
        a0, b0, a1, b1 = a1, b1, a2, b2
    return a1, b1


def jvp_coefficients(poly_x: PolyX) -> Dict[int, Tuple[int, int]]:
    """Map q -> (a_q,b_q) in V=sum_q (a_q+b_q*x)p^q."""
    coefficients: Dict[int, Tuple[int, int]] = {}
    for exponent, scalar in poly_x.items():
        a_poly, b_poly = x_power_in_jvp_basis(exponent)
        for q, value in a_poly.items():
            old = coefficients.get(q, (0, 0))
            coefficients[q] = (old[0] + scalar * value, old[1])
        for q, value in b_poly.items():
            old = coefficients.get(q, (0, 0))
            coefficients[q] = (old[0], old[1] + scalar * value)
    return {q: pair for q, pair in coefficients.items() if pair != (0, 0)}


def host_threshold(crossings: int, components: int) -> Tuple[int, int, int]:
    if crossings < 0 or components < 1:
        raise ValueError("invalid host shadow data")
    b_host = 3 * crossings + components - 1
    b_hat = b_host + 11
    first_residual_vanishing_order = b_hat + 3  # integer r > B_hat+2
    return b_host, b_hat, first_residual_vanishing_order


def audit(length: int, crossings: int, components: int) -> dict:
    polynomial = residual_jones_polynomial(length)
    jvp = jvp_coefficients(polynomial)
    degree = max(jvp, default=-1)
    leading = jvp.get(degree, (0, 0))
    b_host, b_hat, first_vanishing = host_threshold(crossings, components)
    return {
        "length": length,
        "jones_polynomial": polynomial,
        "jvp_degree": degree,
        "leading_jvp_vector": leading,
        "b_host": b_host,
        "b_hat": b_hat,
        "first_residual_vanishing_order": first_vanishing,
        "conditional_conflict": degree >= first_vanishing,
    }


if __name__ == "__main__":
    result = audit(23, 3, 1)
    print("V_23 highest x exponent:", max(result["jones_polynomial"]))
    print("JVP degree:", result["jvp_degree"])
    print("leading (a_q,b_q):", result["leading_jvp_vector"])
    print("B_host, B_hat:", result["b_host"], result["b_hat"])
    print("first r forced to vanish:", result["first_residual_vanishing_order"])
    print("conditional conflict:", result["conditional_conflict"])
