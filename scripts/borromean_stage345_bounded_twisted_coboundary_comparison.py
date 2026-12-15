#!/usr/bin/env python3
"""Stage 345: bounded twisted-coboundary comparison for certified cocycles.

CI publication hardening revision: 2026-12-15.

For every Stage 344 cocycle with a positive norm certificate, search h of
Schreier length <=2 and test g = h^-1 sigma(h) in the presented kernel.
Equality is accepted only by literal free reduction or an explicit product
of <=2 conjugates of defining relators (conjugators length <=1).
This is a bounded positive-certificate search, not a classification.
"""
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KFILE = ROOT / "certificados/borromean_stage342_reidemeister_schreier_kernel.json"
CFILE = ROOT / "certificados/borromean_stage344_bounded_van_kampen_norms.json"
OUT = ROOT / "certificados/borromean_stage345_bounded_twisted_coboundary_comparison.json"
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


def words_upto(n):
    yield []
    frontier = [[]]
    for _ in range(n):
        nxt = []
        for w in frontier:
            for x in ALPHABET:
                if w and w[-1][0] == x[0] and w[-1][1] == -x[1]:
                    continue
                v = w + [x]
                yield v
                nxt.append(v)
        frontier = nxt


def enc(w):
    return [[g, e] for g, e in red(w)]


def key(w):
    return tuple(red(w))


def main():
    kdata = json.loads(KFILE.read_text(encoding="utf-8"))
    cdata = json.loads(CFILE.read_text(encoding="utf-8"))
    relators = [[(g, int(e)) for g, e in w]
                for w in kdata["kernel_presentation"]["relators"]]
    sigma = {g: [(x, int(e)) for x, e in w]
             for g, w in kdata["induced_sigma"]["generator_images"].items()}

    # Bounded normal-closure equality witnesses.
    conjugators = [[]] + [[x] for x in ALPHABET]
    factors, metadata = [], {}
    for ridx, r in enumerate(relators):
        for u in conjugators:
            for sign in (1, -1):
                factor = mul(u, r if sign == 1 else inv(r), inv(u))
                factors.append(factor)
                metadata[key(factor)] = {
                    "relator_index": ridx + 1,
                    "sign": sign,
                    "conjugator": enc(u)
                }
    normal_words = {key([]): []}
    for f in factors:
        normal_words.setdefault(key(f), [metadata[key(f)]])
    for f1 in factors:
        for f2 in factors:
            normal_words.setdefault(key(mul(f1, f2)),
                                    [metadata[key(f1)], metadata[key(f2)]])

    h_words = list(words_upto(2))
    coboundaries = {}
    for h in h_words:
        delta = mul(inv(h), sub(h, sigma))
        # For sigma^3=1, every twisted coboundary has norm one.
        d1 = sub(delta, sigma)
        d2 = sub(d1, sigma)
        norm = mul(delta, d1, d2)
        if norm:
            raise AssertionError("Computed twisted coboundary has nontrivial free norm")
        coboundaries.setdefault(key(delta), enc(h))

    candidates = cdata["results"]["certified_candidates"]
    comparisons = []
    matched = 0
    for item in candidates:
        g = [(x, int(e)) for x, e in item["g"]]
        found = None
        for h in h_words:
            delta = mul(inv(h), sub(h, sigma))
            difference = mul(g, inv(delta))
            if not difference:
                found = {"h": enc(h), "equality": "free_reduction", "relator_factors": []}
                break
            if key(difference) in normal_words:
                found = {
                    "h": enc(h),
                    "equality": "normal_closure_product",
                    "relator_factors": normal_words[key(difference)]
                }
                break
        if found:
            matched += 1
        comparisons.append({
            "g": enc(g),
            "is_bounded_twisted_coboundary": bool(found),
            "witness": found
        })

    payload = {
        "stage": 345,
        "status": "bounded_twisted_coboundary_comparison",
        "search_domain": {
            "input": "Stage 344 candidates with positive norm certificates",
            "twisted_conjugator_word_length_max": 2,
            "normal_closure_conjugator_word_length_max": 1,
            "normal_closure_factors_max": 2,
            "h_words_tested": len(h_words),
            "distinct_bounded_coboundaries": len(coboundaries)
        },
        "results": {
            "input_certified_cocycles": len(candidates),
            "matched_as_bounded_coboundaries": matched,
            "without_bounded_witness": len(candidates) - matched,
            "comparisons": comparisons
        },
        "limits": [
            "Only the Stage 344 finite list of positively certified cocycles is compared.",
            "Twisted conjugators have length at most two.",
            "Equality modulo the kernel relators is searched using at most two conjugates with conjugators of length at most one.",
            "No unmatched candidate is thereby proved nontrivial in H^1.",
            "The output is not a classification of H^1(C3,K) or H^1(C3,G)."
        ],
        "verifier": "scripts/borromean_stage345_bounded_twisted_coboundary_comparison.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Stage 344 certified cocycles compared: {len(candidates)}")
    print(f"Bounded twisted-coboundary witnesses: {matched}")
    print(f"Without bounded witness: {len(candidates) - matched}")


if __name__ == "__main__":
    main()
