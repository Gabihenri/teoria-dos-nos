#!/usr/bin/env python3
"""Stage 346: explicit Schreier normal-closure certificates for sigma(relators).

For each of the eight Reidemeister-Schreier relators R_i, this constructs
sigma(R_i) as a product of conjugates of the eight kernel relators.  The
construction transports the Stage 340 ambient normal-closure identities
through the Schreier transversal and verifies every identity by exact
free reduction after expanding Schreier generators into ambient generators.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KFILE = ROOT / "certificados/borromean_stage342_reidemeister_schreier_kernel.json"
SIGFILE = ROOT / "certificados/borromean_stage332_order_three_geometric_symmetry.json"
NFILE = ROOT / "certificados/borromean_stage340_explicit_normal_closure_sigma.json"
OUT = ROOT / "certificados/borromean_stage346_schreier_action_relator_certificates.json"

A, B, C = "g68", "g665", "g668"
NAMES = (A, B, C)
QIMAGE = {A: (1, 1), B: (1, 0), C: (1, 1)}
REPS = {
    (0, 0): [],
    (1, 0): [(B, 1)],
    (1, 1): [(C, 1)],
    (0, 1): [(B, 1), (C, 1)]
}
QORDER = [(0, 0), (1, 0), (1, 1), (0, 1)]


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


def mul(*ws):
    return red([x for w in ws for x in w])


def sub(w, mapping):
    out = []
    for g, e in w:
        im = mapping[g]
        out.extend(im if e == 1 else inv(im))
    return red(out)


def xor(x, y):
    return (x[0] ^ y[0], x[1] ^ y[1])


def quotient(w):
    q = (0, 0)
    for g, e in w:
        if e not in (1, -1):
            raise ValueError("letter exponent must be +/-1")
        # All three quotient images have order two.
        q = xor(q, QIMAGE[g])
    return q


def enc(w):
    return [[g, e] for g, e in red(w)]


def main():
    kd = json.loads(KFILE.read_text(encoding="utf-8"))
    sd = json.loads(SIGFILE.read_text(encoding="utf-8"))
    nd = json.loads(NFILE.read_text(encoding="utf-8"))
    schreier = {g: [(x, int(e)) for x, e in w]
                for g, w in kd["kernel_presentation"]["generators"].items()}
    krel = [[(g, int(e)) for g, e in w]
            for w in kd["kernel_presentation"]["relators"]]
    sigma = {g: [(x, int(e)) for x, e in w]
             for g, w in sd["sigma_on_tietze_generators"].items()}
    sigma_k = {g: [(x, int(e)) for x, e in w]
               for g, w in kd["induced_sigma"]["generator_images"].items()}
    assert len(krel) == 8 and len(schreier) == 9

    # Reconstruct Schreier rewriting edges in the exact Stage 342 transversal.
    edge = {}
    for q, t in REPS.items():
        for x in NAMES:
            qnext = xor(q, QIMAGE[x])
            word = mul(t, [(x, 1)], inv(REPS[qnext]))
            edge[(q, x)] = [] if not word else [(next(
                name for name, ambient in schreier.items() if ambient == word
            ), 1)]

    def rewrite(word):
        q = (0, 0)
        out = []
        for x, e in word:
            if e == 1:
                out.extend(edge[(q, x)])
                q = xor(q, QIMAGE[x])
            else:
                qprev = xor(q, QIMAGE[x])
                out.extend(inv(edge[(qprev, x)]))
                q = qprev
        return red(out), q

    def expand(word):
        return sub(word, schreier)

    # Confirm every stored Schreier relator is the rewrite of t R t^-1.
    ambient_relators = {
        "A": [(g, int(e)) for g, e in nd["presentation"]["relators"]["A"]],
        "B": [(g, int(e)) for g, e in nd["presentation"]["relators"]["B"]]
    }
    for qi, q in enumerate(QORDER):
        t = REPS[q]
        for ri, name in enumerate(("A", "B")):
            expected = mul(t, ambient_relators[name], inv(t))
            rw, end = rewrite(expected)
            assert end == (0, 0)
            assert rw == krel[2 * qi + ri]

    # Stage 340 gives sigma(A)= y1 B^-1 y1^-1 * y2 A^-1 y2^-1,
    # and sigma(B)= z A z^-1. Build the corresponding ambient factors.
    certA = nd["sigma_A_normal_closure_certificate"]
    certB = nd["sigma_B_normal_closure_certificate"]
    y1 = [(g, int(e)) for g, e in certA["y1"]]
    y2 = [(g, int(e)) for g, e in certA["y2"]]
    z = [(g, int(e)) for g, e in certB["z"]]
    ambient_decompositions = {
        "A": [(y1, "B", -1), (y2, "A", -1)],
        "B": [(z, "A", 1)]
    }

    all_certificates = []
    for qi, q in enumerate(QORDER):
        t = REPS[q]
        sigma_t = sub(t, sigma)
        for ri, source_name in enumerate(("A", "B")):
            factors = []
            expanded_product = []
            for y, rel_name, sign in ambient_decompositions[source_name]:
                ambient_conjugator = mul(sigma_t, y)
                qx = quotient(ambient_conjugator)
                tq = REPS[qx]
                kernel_conjugator_ambient = mul(ambient_conjugator, inv(tq))
                u, endpoint = rewrite(kernel_conjugator_ambient)
                assert endpoint == (0, 0)
                rel_qi = QORDER.index(qx)
                rel_ri = 0 if rel_name == "A" else 1
                rel_index = 2 * rel_qi + rel_ri
                factors.append({
                    "kernel_conjugator": enc(u),
                    "kernel_relator_index": rel_index + 1,
                    "sign": sign,
                    "coset_of_ambient_conjugator": list(qx),
                    "ambient_conjugator": enc(ambient_conjugator)
                })
                expanded_factor = mul(
                    expand(u),
                    mul(tq, ambient_relators[rel_name], inv(tq))
                    if sign == 1 else
                    inv(mul(tq, ambient_relators[rel_name], inv(tq))),
                    inv(expand(u))
                )
                expanded_product = mul(expanded_product, expanded_factor)

            target_ambient = mul(
                sigma_t,
                sub(ambient_relators[source_name], sigma),
                inv(sigma_t)
            )
            assert expanded_product == target_ambient

            # Independently compute sigma of the stored Schreier relator.
            target_schreier = sub(krel[2 * qi + ri], sigma_k)
            assert expand(target_schreier) == target_ambient
            all_certificates.append({
                "kernel_relator_index": 2 * qi + ri + 1,
                "coset": list(q),
                "source_relator": source_name,
                "sigma_image": enc(target_schreier),
                "normal_closure_factors": factors,
                "expanded_identity_verified": True,
                "verification": "exact free reduction in ambient free group"
            })

    payload = {
        "stage": 346,
        "status": "all_eight_schreier_relator_images_have_explicit_normal_closure_certificates",
        "kernel_presentation_relator_count": len(krel),
        "certified_relator_images": len(all_certificates),
        "certificates": all_certificates,
        "checks": {
            "schreier_relators_reconstructed_from_transversal": True,
            "stage340_ambient_decompositions_reused": True,
            "all_conjugators_decomposed_as_kernel_word_times_transversal": True,
            "all_eight_expanded_identities_verified": True
        },
        "interpretation": [
            "The induced sigma images send every defining relator of the Schreier presentation into its normal closure.",
            "Together with sigma^3=1 in the ambient free group and invariance of K, this certifies the induced order-three automorphism on the presented kernel."
        ],
        "scope_limits": [
            "This certifies preservation of the defining normal subgroup, not injectivity by itself; the inverse is sigma^2.",
            "It does not classify H^1(C3,K) or H^1(C3,G).",
            "It does not count conjugacy classes of order-three subgroups or singular link components."
        ],
        "verifier": "scripts/borromean_stage346_schreier_action_relator_certificates.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Schreier relator images certified: {len(all_certificates)}")
    print("All eight expanded identities verified by exact free reduction.")


if __name__ == "__main__":
    main()
