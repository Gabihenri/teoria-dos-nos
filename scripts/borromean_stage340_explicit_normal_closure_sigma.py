#!/usr/bin/env python3
"""Stage 340: explicit normal-closure certificates for the C3 action.

Transport sigma through the marked Nielsen isomorphism phi to the cyclic
Wirtinger permutation tau.  The Stage 329 identity
    R1 = U ((m2^-1 R2 m2)(V R3 V^-1)) U^-1
then gives explicit products of conjugates of the two reduced relators A,B.
All checks are literal free-group reductions; no bounded search is used.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
S329 = ROOT / "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
S332 = ROOT / "certificados/borromean_stage332_order_three_geometric_symmetry.json"
S318 = ROOT / "certificados/borromean_stage318_tietze_loop_reduction.json"
OUT = ROOT / "certificados/borromean_stage340_explicit_normal_closure_sigma.json"


def red(w):
    out = []
    for g, e in w:
        if out and out[-1][0] == g and out[-1][1] == -e:
            out.pop()
        else:
            out.append((g, e))
    return out


def inv(w):
    return [(g, -e) for g, e in reversed(w)]


def mul(*words):
    return red([x for w in words for x in w])


def sub(w, mapping):
    out = []
    for g, e in w:
        image = mapping[g]
        out.extend(image if e == 1 else inv(image))
    return red(out)


def eq(x, y):
    return red(x) == red(y)


def encode(w):
    return [[g, e] for g, e in red(w)]


def main():
    j = json.loads(S329.read_text(encoding="utf-8"))
    k = json.loads(S332.read_text(encoding="utf-8"))
    tietze = json.loads(S318.read_text(encoding="utf-8"))

    phi = {g: [(x, int(e)) for x, e in w]
           for g, w in j["free_group_automorphism"]["phi_semisimplicial_to_wirtinger"].items()}
    psi = {g: [(x, int(e)) for x, e in w]
           for g, w in j["free_group_automorphism"]["psi_wirtinger_to_semisimplicial"].items()}
    sigma = {g: [(x, int(e)) for x, e in w]
             for g, w in k["sigma_on_tietze_generators"].items()}
    A, B = [[(g, int(e)) for g, e in w]
            for w in j["source_presentation"]["distinct_relators_after_tietze"]]
    R = {name: [(g, int(e)) for g, e in w]
         for name, w in j["target_presentation"]["relators"].items()}
    tau = {"m1": [("m2", 1)], "m2": [("m3", 1)], "m3": [("m1", 1)]}

    # Check phi and psi on each free generator.
    for g in ("g68", "g665", "g668"):
        assert eq(sub(phi[g], psi), [(g, 1)])
    for g in ("m1", "m2", "m3"):
        assert eq(sub(psi[g], phi), [(g, 1)])

    # Check equivariance and exact order three on the free generators.
    for g in ("g68", "g665", "g668"):
        assert eq(sub(sigma[g], phi), sub(phi[g], tau))
        assert eq(sub(sub(sigma[g], sigma), sigma), [(g, 1)])
    # The induced map is nontrivial already on the free abelianization Z^3.
    names = ("g68", "g665", "g668")
    sigma_matrix_columns = [[sum(e for name, e in sigma[g] if name == target)
                             for target in names] for g in names]
    identity_columns = [[1 if i == j else 0 for i in range(3)] for j in range(3)]
    assert sigma_matrix_columns != identity_columns

    # Check cyclic relator permutation exactly.
    assert eq(sub(R["R1"], tau), R["R2"])
    assert eq(sub(R["R2"], tau), R["R3"])
    assert eq(sub(R["R3"], tau), R["R1"])

    # Stage 329's explicit redundant-relator certificate.
    cert = j["redundant_wirtinger_relator_certificate"]
    U = [(g, int(e)) for g, e in cert["U"]]
    V = [(g, int(e)) for g, e in cert["V"]]
    P = [(g, int(e)) for g, e in cert["P"]]
    m2inv = [("m2", -1)]
    P_rebuilt = mul(m2inv, R["R2"], [("m2", 1)],
                    V, R["R3"], inv(V))
    assert eq(P, P_rebuilt)
    assert eq(R["R1"], mul(U, inv(P), inv(U)))

    # Stage 329's marking of the reduced relators.
    C = [(g, int(e)) for g, e in j["relator_images"]["phi_A_conjugacy"]["C"]]
    assert eq(sub(A, phi), mul(C, inv(R["R3"]), inv(C)))
    assert eq(sub(B, phi), inv(R["R2"]))

    # For sigma(A): phi(sigma(A)) = tau(C) R1^-1 tau(C)^-1.
    tauC = sub(C, tau)
    x1 = mul(tauC, U, m2inv)
    x2 = mul(tauC, U, V)
    # R2 = phi(B^-1), R3 = phi(C^-1 A^-1 C).
    y1 = sub(x1, psi)
    y2 = sub(mul(x2, inv(C)), psi)
    factor_B = mul(y1, inv(B), inv(y1))
    factor_A = mul(y2, inv(A), inv(y2))
    sigma_A_cert = mul(factor_B, factor_A)

    # For sigma(B): phi(sigma(B)) = R3^-1 = C^-1 phi(A) C.
    z = sub(inv(C), psi)
    sigma_B_cert = mul(z, A, inv(z))

    # Compute sigma on A,B in the semisimplicial free group.
    actual_sigma_A = sub(A, sigma)
    actual_sigma_B = sub(B, sigma)
    assert eq(actual_sigma_A, sigma_A_cert)
    assert eq(actual_sigma_B, sigma_B_cert)

    # Independent transport check: phi(actual sigma(word)) = tau(phi(word)).
    assert eq(sub(actual_sigma_A, phi), sub(sub(A, phi), tau))
    assert eq(sub(actual_sigma_B, phi), sub(sub(B, phi), tau))

    payload = {
        "stage": 340,
        "status": "explicit_normal_closure_certificates_for_sigma_relators_verified",
        "presentation": {"generators": ["g68", "g665", "g668"],
                         "relators": {"A": encode(A), "B": encode(B)}},
        "transport": {
            "phi_psi_mutual_inverse_on_generators": True,
            "phi_sigma_equals_tau_phi_on_generators": True,
            "sigma_cubed_identity_on_free_generators": True,
            "abelianization_matrix_columns": sigma_matrix_columns,
            "induced_order_exactly_three": True,
            "tau": {"m1": "m2", "m2": "m3", "m3": "m1"},
            "tau_relator_cycle": ["R1 -> R2", "R2 -> R3", "R3 -> R1"]
        },
        "wirtinger_redundancy": {
            "U": encode(U), "V": encode(V), "P": encode(P),
            "identity": "R1 = U P^-1 U^-1",
            "P": "(m2^-1 R2 m2)(V R3 V^-1)",
            "verified_by_free_reduction": True
        },
        "sigma_A_normal_closure_certificate": {
            "identity": "sigma(A) = y1 B^-1 y1^-1 * y2 A^-1 y2^-1",
            "y1": encode(y1), "y2": encode(y2),
            "actual_word": encode(actual_sigma_A),
            "certificate_word": encode(sigma_A_cert),
            "verified_by_free_reduction": True
        },
        "sigma_B_normal_closure_certificate": {
            "identity": "sigma(B) = z A z^-1",
            "z": encode(z),
            "actual_word": encode(actual_sigma_B),
            "certificate_word": encode(sigma_B_cert),
            "verified_by_free_reduction": True
        },
        "conclusion": [
            "sigma(A) and sigma(B) belong to the normal closure of A,B.",
            "Thus sigma induces an endomorphism of G=<g68,g665,g668 | A,B>.",
            "Since sigma^3 is the identity and the induced action is nontrivial on H1(G;Z)=Z^3, the induced automorphism has exact order three.",
            "The certificate proves invariance of the defining normal subgroup; it does not classify H^1(C3,G)."
        ],
        "scope_limits": [
            "No completeness theorem for nonabelian cocycles is established.",
            "No count of conjugacy classes of order-three subgroups or singular link components is established.",
            "All identities in this certificate are checked by exact free reduction after explicit substitutions."
        ],
        "verifier": "scripts/borromean_stage340_explicit_normal_closure_sigma.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Nielsen maps are mutual inverses: PASS")
    print("Equivariance phi sigma = tau phi: PASS")
    print("Wirtinger relator cycle: PASS")
    print("Stage 329 redundant-relator identity: PASS")
    print("sigma(A) explicit product of conjugates of A,B: PASS")
    print("sigma(B) explicit conjugate of A: PASS")
    print("Stage 340: NORMAL-CLOSURE INVARIANCE CERTIFIED")


if __name__ == "__main__":
    main()
