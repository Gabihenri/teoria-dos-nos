#!/usr/bin/env python3
"""Stage 339: exact free-word audit of the relator orbit under sigma.

This script intentionally distinguishes free equality from equality in
G=<a,b,c | A,B>.  It verifies sigma^3=id on F and records sigma(A), sigma(B)
and their second images.  It does NOT claim these images are literally A^±1
or B^±1, and does not fabricate normal-closure certificates.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "certificados/borromean_stage339_relator_orbit_audit.json"
SIGMA = {
    "a": (("a", -1), ("b", 1), ("c", 1)),
    "b": (("a", -1), ("b", 1)),
    "c": (("b", -1),),
}
A = (("a",-1),("b",1),("c",1),("b",-1),("a",1),
     ("b",1),("a",-1),("c",-1),("a",1),("b",-1))
B = (("a",-1),("b",1),("c",-1),("b",-1),("c",1),
     ("a",1),("b",-1),("c",-1),("b",1),("c",1))


def reduce_word(word):
    stack = []
    for x in word:
        if stack and stack[-1][0] == x[0] and stack[-1][1] == -x[1]:
            stack.pop()
        else:
            stack.append(x)
    return tuple(stack)


def inverse(word):
    return tuple((g, -s) for g, s in reversed(word))


def sigma(word):
    out = []
    for g, sign in word:
        image = SIGMA[g] if sign == 1 else inverse(SIGMA[g])
        out.extend(image)
    return reduce_word(out)


def encode(word):
    return " ".join(g if s == 1 else g + "^-1" for g, s in word)


def main():
    generators = ("a", "b", "c")
    sigma3_generators = {g: sigma(sigma(sigma(((g, 1),)))) == ((g, 1),)
                         for g in generators}
    assert all(sigma3_generators.values())
    A1, B1 = sigma(A), sigma(B)
    A2, B2 = sigma(A1), sigma(B1)
    assert sigma(A2) == A and sigma(B2) == B
    payload = {
        "stage": 339,
        "status": "exact_free_relator_orbit_computed_normal_closure_certificates_open",
        "presentation": {
            "generators": ["a=g68", "b=g665", "c=g668"],
            "A": encode(A),
            "B": encode(B)
        },
        "sigma": {
            "a": "a^-1 b c",
            "b": "a^-1 b",
            "c": "b^-1"
        },
        "free_group_orbit": {
            "sigma_A": encode(A1),
            "sigma_B": encode(B1),
            "sigma2_A": encode(A2),
            "sigma2_B": encode(B2),
            "sigma3_A_equals_A": True,
            "sigma3_B_equals_B": True,
            "sigma3_on_generators": sigma3_generators
        },
        "literal_matching": {
            "sigma_A_is_A_or_inverse": A1 in (A, inverse(A)),
            "sigma_A_is_B_or_inverse": A1 in (B, inverse(B)),
            "sigma_B_is_A_or_inverse": B1 in (A, inverse(A)),
            "sigma_B_is_B_or_inverse": B1 in (B, inverse(B))
        },
        "proof_scope": [
            "All substitutions and reductions are exact in the free group F(a,b,c).",
            "The order-three identity sigma^3=id is verified on generators and on A,B.",
            "The images sigma(A), sigma(B) are not identified by literal free equality with A^±1 or B^±1.",
            "To prove sigma descends to the presented quotient by an independent presentation-level route, explicit normal-closure certificates or the already established Nielsen-Wirtinger transport must be cited.",
            "This orbit computation does not classify quotient cocycles or H^1(C3,G)."
        ],
        "next_obligation": "Produce explicit products of conjugates of A^±1 and B^±1 for sigma(A) and sigma(B), or derive them mechanically from the Wirtinger relator permutation with a checked Nielsen substitution."
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\\n", encoding="utf-8")
    print("sigma^3 on generators: PASS")
    print("sigma^3 on A,B: PASS")
    print("Relator orbit computed by exact free reduction: PASS")
    print("Normal-closure certificates: NOT YET PROVIDED")
    print("Nonabelian H^1 classification: NOT CLAIMED")


if __name__ == "__main__":
    main()
