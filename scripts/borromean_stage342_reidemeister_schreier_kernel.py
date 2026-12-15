#!/usr/bin/env python3
"""Stage 342: Reidemeister-Schreier presentation of K=ker(G -> V4).

The four transversal representatives are 1, b, c, bc, where
a=g68, b=g665, c=g668 and their V4 images are m3,m1,m3.
The verifier computes all Schreier generators, eight relators, and the
induced C3 action by exact free-group rewriting.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
A4_FILE = ROOT / "certificados/borromean_stage337_A4_equivariant_finite_quotient.json"
REL_FILE = ROOT / "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
SIGMA_FILE = ROOT / "certificados/borromean_stage332_order_three_geometric_symmetry.json"
OUT = ROOT / "certificados/borromean_stage342_reidemeister_schreier_kernel.json"

NAMES = ("g68", "g665", "g668")
A, B, C = NAMES
IDENTITY = (0, 0)


def red(word):
    out = []
    for g, e in word:
        if out and out[-1][0] == g and out[-1][1] == -e:
            out.pop()
        else:
            out.append((g, e))
    return out


def inv(word):
    return [(g, -e) for g, e in reversed(word)]


def mul(*words):
    return red([x for word in words for x in word])


def substitute(word, mapping):
    out = []
    for g, e in word:
        image = mapping[g]
        out.extend(image if e == 1 else inv(image))
    return red(out)


def xor(x, y):
    return (x[0] ^ y[0], x[1] ^ y[1])


def encode(word):
    return [[g, e] for g, e in red(word)]


def main():
    a4 = json.loads(A4_FILE.read_text(encoding="utf-8"))
    rel_data = json.loads(REL_FILE.read_text(encoding="utf-8"))
    sym = json.loads(SIGMA_FILE.read_text(encoding="utf-8"))

    # Identify the V4 images from the independently certified A4 map.
    m = a4["meridian_images"]
    g = a4["tietze_generator_images"]
    assert g[A] == m["m3"]
    assert g[B] == m["m1"]
    assert g[C] == m["m3"]
    # V4 coordinates in basis (m1,m2), with m3=m1+m2.
    q_image = {A: (1, 1), B: (1, 0), C: (1, 1)}

    # Schreier transversal, one representative for each quotient element.
    reps = {
        (0, 0): [],
        (1, 0): [(B, 1)],
        (1, 1): [(C, 1)],
        (0, 1): [(B, 1), (C, 1)]
    }
    assert len(set(reps)) == 4

    # Build Schreier generators t*x*rep(tx)^-1 for positive letters.
    schreier = {}
    edge = {}
    for q, t in reps.items():
        for x in NAMES:
            q_next = xor(q, q_image[x])
            word = mul(t, [(x, 1)], inv(reps[q_next]))
            if word:
                name = f"s{len(schreier) + 1}"
                schreier[name] = word
                edge[(q, x)] = [(name, 1)]
            else:
                edge[(q, x)] = []

    assert len(schreier) == 9  # Schreier rank 1 + 4(3-1).

    def rewrite(word):
        q = IDENTITY
        result = []
        for x, exponent in word:
            if exponent == 1:
                result.extend(edge[(q, x)])
                q = xor(q, q_image[x])
            else:
                q_previous = xor(q, q_image[x])
                result.extend(inv(edge[(q_previous, x)]))
                q = q_previous
        return red(result), q

    source_relators = [
        [(x, int(e)) for x, e in word]
        for word in rel_data["source_presentation"]["distinct_relators_after_tietze"]
    ]
    assert len(source_relators) == 2
    schreier_relators = []
    relator_origins = []
    for q, t in reps.items():
        for index, relator in enumerate(source_relators, start=1):
            conjugate = mul(t, relator, inv(t))
            rewritten, endpoint = rewrite(conjugate)
            assert endpoint == IDENTITY
            schreier_relators.append(rewritten)
            relator_origins.append({
                "coset": list(q), "transversal": encode(t),
                "source_relator": index, "rewritten": encode(rewritten)
            })
    assert len(schreier_relators) == 8
    assert all(schreier_relators)

    sigma = {
        name: [(x, int(e)) for x, e in word]
        for name, word in sym["sigma_on_tietze_generators"].items()
    }
    sigma_schreier = {}
    for name, word in schreier.items():
        image_free = substitute(word, sigma)
        rewritten, endpoint = rewrite(image_free)
        assert endpoint == IDENTITY
        sigma_schreier[name] = rewritten

    # Sigma^3 is the identity in the ambient free group, so it fixes K;
    # its induced action on the presented K is represented by these words.
    payload = {
        "stage": 342,
        "status": "reidemeister_schreier_presentation_and_induced_action_computed",
        "ambient_presentation": {
            "generators": list(NAMES),
            "relators": [encode(w) for w in source_relators]
        },
        "quotient_map": {
            "target": "V4 = F2^2",
            "basis": ["m1", "m2"],
            "generator_images": {name: list(q_image[name]) for name in NAMES},
            "kernel_index": 4,
            "transversal": {str(list(q)): encode(t) for q, t in reps.items()}
        },
        "kernel_presentation": {
            "generators": {name: encode(word) for name, word in schreier.items()},
            "generator_count": len(schreier),
            "relators": [encode(w) for w in schreier_relators],
            "relator_count": len(schreier_relators),
            "relator_origins": relator_origins,
            "schreier_rank_check": "1 + 4*(3-1) = 9",
            "verified": True
        },
        "induced_sigma": {
            "generator_images": {name: encode(word) for name, word in sigma_schreier.items()},
            "all_images_rewrite_to_identity_coset": True,
            "ambient_sigma_cubed_identity": True,
            "relator_preservation_as_presentation_map": "follows from ambient sigma preserving the normal closure and K being invariant; an explicit rewritten relator-combination certificate is still required",
            "complete_action_relator_certificate": False
        },
        "scope_limits": [
            "The Reidemeister-Schreier presentation is an exact finite presentation of K.",
            "The induced images are exact Schreier rewrites of sigma on the nine generators.",
            "This stage does not solve the nonabelian norm equation in K.",
            "A separate explicit certificate that the induced images preserve the eight Schreier relators is still required before using the presentation as a standalone automorphism presentation."
        ],
        "verifier": "scripts/borromean_stage342_reidemeister_schreier_kernel.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("V4 quotient and four Schreier cosets: PASS")
    print("Nine Schreier generators: PASS")
    print("Eight rewritten relators: PASS")
    print("Induced sigma images on all Schreier generators: PASS")
    print("Stage 342: REIDEMEISTER-SCHREIER PRESENTATION GENERATED")


if __name__ == "__main__":
    main()
