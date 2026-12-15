#!/usr/bin/env python3
"""Stage 343: bounded free-word search for cocycles in the Schreier kernel.

This is deliberately a bounded experiment, not a decision procedure for
H^1(C3,K). It tests words of Schreier length <=3, free-reduces the norm,
and searches twisted coboundary witnesses of length <=2.
"""
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage342_reidemeister_schreier_kernel.json"
OUT = ROOT / "certificados/borromean_stage343_bounded_kernel_cocycle_search.json"
GENS = tuple(f"s{i}" for i in range(1, 10))
ALPHABET = tuple((g, e) for g in GENS for e in (1, -1))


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
    return red([x for w in words for x in w])


def sub(word, mapping):
    out = []
    for g, e in word:
        image = mapping[g]
        out.extend(image if e == 1 else inv(image))
    return red(out)


def words_upto(maxlen):
    yield []
    frontier = [[]]
    for _ in range(maxlen):
        nxt = []
        for w in frontier:
            for letter in ALPHABET:
                if w and w[-1][0] == letter[0] and w[-1][1] == -letter[1]:
                    continue
                v = w + [letter]
                yield v
                nxt.append(v)
        frontier = nxt


def enc(w):
    return [[g, e] for g, e in red(w)]


def main():
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    raw = data["induced_sigma"]["generator_images"]
    sigma = {g: [(x, int(e)) for x, e in raw[g]] for g in GENS}
    sigma2 = {g: sub(sigma[g], sigma) for g in GENS}

    # Exact free-group check that the induced substitution has order 3.
    sigma3 = {g: sub(sigma2[g], sigma) for g in GENS}
    order3_free = all(red(sigma3[g]) == [(g, 1)] for g in GENS)

    candidates = []
    tested = 0
    for w in words_upto(3):
        if not w:
            continue
        tested += 1
        w1 = sub(w, sigma)
        w2 = sub(w1, sigma)
        norm = mul(w, w1, w2)
        if not norm:
            candidates.append(w)

    witnesses = {}
    witness_words = list(words_upto(2))
    for gword in candidates:
        key = json.dumps(enc(gword), separators=(",", ":"))
        for h in witness_words:
            cob = mul(inv(h), sub(h, sigma))
            if cob == gword:
                witnesses[key] = enc(h)
                break

    unresolved = [enc(w) for w in candidates
                  if json.dumps(enc(w), separators=(",", ":")) not in witnesses]
    payload = {
        "stage": 343,
        "status": "bounded_free_word_cocycle_search",
        "search_domain": {
            "group": "free group on nine Schreier generators mapping onto K",
            "cocycle_word_length_max": 3,
            "twisted_conjugator_word_length_max": 2,
            "reduced_words_tested": tested,
            "alphabet_size": 18
        },
        "induced_action": {
            "sigma_cubed_identity_in_free_schreier_group": order3_free,
            "generator_images": {g: enc(sigma[g]) for g in GENS}
        },
        "results": {
            "free_norm_one_candidates": len(candidates),
            "candidates": [enc(w) for w in candidates],
            "coboundary_witnesses_found": len(witnesses),
            "witnesses": witnesses,
            "candidates_without_bounded_witness": unresolved
        },
        "interpretation": [
            "Every listed candidate has norm exactly one by free reduction, hence defines a cocycle in K.",
            "Every listed witness proves the corresponding candidate is a twisted coboundary.",
            "Absence of a witness up to length two is not evidence of nontriviality.",
            "The search does not detect cocycles whose norm is a nontrivial product of conjugates of the Schreier relators.",
            "This finite search does not classify H^1(C3,K) or H^1(C3,G)."
        ],
        "verifier": "scripts/borromean_stage343_bounded_kernel_cocycle_search.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Reduced Schreier words tested (length <= 3): {tested}")
    print(f"Free norm-one candidates: {len(candidates)}")
    print(f"Bounded twisted-coboundary witnesses (length <= 2): {len(witnesses)}")
    print(f"Candidates without bounded witness: {len(unresolved)}")
    print(f"Induced sigma^3 identity in free Schreier group: {order3_free}")


if __name__ == "__main__":
    main()
