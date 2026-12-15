#!/usr/bin/env python3
"""Stage 344: bounded normal-closure certificates for Schreier norm words.

Enumerates candidate g in the nine-generator Schreier alphabet up to length 2.
For each norm N(g), tests exact free equality against products of at most two
conjugates of the eight defining relators, with conjugators of length <=1.
This is a certificate search only; failure is inconclusive.
"""
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KFILE = ROOT / "certificados/borromean_stage342_reidemeister_schreier_kernel.json"
OUT = ROOT / "certificados/borromean_stage344_bounded_van_kampen_norms.json"
GENS = tuple(f"s{i}" for i in range(1, 10))
ALPHABET = tuple((g, e) for g in GENS for e in (1, -1))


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


def words_exact(n):
    if n == 0:
        yield []
        return
    for tail in itertools.product(ALPHABET, repeat=n):
        if any(tail[i][0] == tail[i+1][0] and tail[i][1] == -tail[i+1][1]
               for i in range(n-1)):
            continue
        yield list(tail)


def enc(w):
    return [[g, e] for g, e in red(w)]


def key(w):
    return tuple(red(w))


def main():
    data = json.loads(KFILE.read_text(encoding="utf-8"))
    relators = [[(g, int(e)) for g, e in w]
                for w in data["kernel_presentation"]["relators"]]
    sigma = {g: [(x, int(e)) for x, e in w]
             for g, w in data["induced_sigma"]["generator_images"].items()}
    sigma2 = {g: sub(sigma[g], sigma) for g in GENS}

    # Candidate conjugators of length zero or one.
    conjugators = [[]] + [[x] for x in ALPHABET]
    factors = []
    factor_meta = {}
    for ridx, r in enumerate(relators):
        for u in conjugators:
            for sign in (1, -1):
                rr = r if sign == 1 else inv(r)
                factor = mul(u, rr, inv(u))
                factors.append(factor)
                factor_meta[key(factor)] = {
                    "relator_index": ridx + 1,
                    "sign": sign,
                    "conjugator": enc(u)
                }

    # Products of <=2 conjugates. Store exact free words and their witnesses.
    normal_words = {key([]): []}
    for f in factors:
        normal_words.setdefault(key(f), [factor_meta[key(f)]])
    for f1 in factors:
        for f2 in factors:
            product = mul(f1, f2)
            normal_words.setdefault(
                key(product),
                [factor_meta[key(f1)], factor_meta[key(f2)]]
            )

    tested = 0
    norm_candidates = []
    certified = []
    for n in (1, 2):
        for g in words_exact(n):
            tested += 1
            g1 = sub(g, sigma)
            g2 = sub(g1, sigma)
            norm = mul(g, g1, g2)
            if not norm:
                norm_candidates.append({"g": enc(g), "norm": []})
                certified.append({
                    "g": enc(g), "norm": [],
                    "certificate": {"type": "free_reduction", "factors": []}
                })
            elif key(norm) in normal_words:
                norm_candidates.append({"g": enc(g), "norm": enc(norm)})
                certified.append({
                    "g": enc(g), "norm": enc(norm),
                    "certificate": {
                        "type": "product_of_conjugates",
                        "factors": normal_words[key(norm)]
                    }
                })

    payload = {
        "stage": 344,
        "status": "bounded_van_kampen_norm_certificate_search",
        "search_domain": {
            "cocycle_candidates_word_lengths": [1, 2],
            "normal_closure_conjugator_word_length_max": 1,
            "normal_closure_factors_max": 2,
            "reduced_candidate_words_tested": tested,
            "relator_count": len(relators)
        },
        "results": {
            "norm_one_candidates_certified": len(certified),
            "certified_candidates": certified
        },
        "certificate_semantics": {
            "identity": "N_sigma(g) = product_j u_j R_{i_j}^{epsilon_j} u_j^-1",
            "verification": "literal free reduction of N_sigma(g) times inverse of the displayed product",
            "validity": "Each certificate proves N_sigma(g)=1 in the presented kernel K."
        },
        "limits": [
            "Only candidate words of length one or two are examined.",
            "Only products of at most two conjugates with conjugators of length at most one are searched.",
            "A failed search is inconclusive and does not imply a nontrivial norm.",
            "This stage does not classify H^1(C3,K) or H^1(C3,G)."
        ],
        "verifier": "scripts/borromean_stage344_bounded_van_kampen_norms.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Candidate words tested: {tested}")
    print(f"Norm-one candidates with explicit certificates: {len(certified)}")


if __name__ == "__main__":
    main()
