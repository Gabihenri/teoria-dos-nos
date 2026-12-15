#!/usr/bin/env python3
"""Stage 494: exact bracket and connectivity audit of both Markov stabilizations."""
from __future__ import annotations
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE4 = (
    (0, 1), (1, 1), (2, -1), (1, 1),
    (0, 1), (0, 1), (2, 1), (1, -1),
    (0, -1), (0, 1), (1, -1), (0, 1),
    (2, 1), (0, 1), (1, 1), (0, -1),
)


def canonical(labels):
    renumber, out = {}, []
    for x in labels:
        if x not in renumber:
            renumber[x] = len(renumber)
        out.append(renumber[x])
    return tuple(out)


def transition(n, partition, generator, smoothing):
    parent = list(range(3 * n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[b] = a

    for a in range(2 * n):
        for b in range(a):
            if partition[a] == partition[b]:
                union(a, b)
    i = generator
    for k in range(n):
        if k not in (i, i + 1):
            union(n + k, 2 * n + k)
    if smoothing == "I":
        union(n + i, 2 * n + i)
        union(n + i + 1, 2 * n + i + 1)
    elif smoothing == "E":
        union(n + i, n + i + 1)
        union(2 * n + i, 2 * n + i + 1)
    else:
        raise ValueError(smoothing)

    live = {find(k) for k in range(n)}
    live.update(find(2 * n + k) for k in range(n))
    roots = {find(k) for k in range(3 * n)}
    closed = len(roots - live)
    target = canonical([find(k) for k in range(n)] +
                       [find(2 * n + k) for k in range(n)])
    return target, closed


def multiply_delta(poly):
    result = defaultdict(int)
    for exponent, coefficient in poly.items():
        result[exponent + 2] -= coefficient
        result[exponent - 2] -= coefficient
    return {e: c for e, c in result.items() if c}


def shift_poly(poly, shift, sign=1):
    return {e + shift: sign * c for e, c in poly.items() if c}


def exact_closure_bracket(n, word):
    initial = tuple(range(n)) + tuple(range(n))
    states = {initial: {0: 1}}
    layer_counts = [1]
    for generator, crossing_sign in word:
        following = {}
        for partition, polynomial in states.items():
            for smoothing, weight in (("I", crossing_sign), ("E", -crossing_sign)):
                target, closed = transition(n, partition, generator, smoothing)
                contribution = polynomial
                for _ in range(closed):
                    contribution = multiply_delta(contribution)
                destination = following.setdefault(target, defaultdict(int))
                for exponent, coefficient in contribution.items():
                    destination[exponent + weight] += coefficient
        states = {
            p: {e: c for e, c in poly.items() if c}
            for p, poly in following.items()
        }
        states = {p: poly for p, poly in states.items() if poly}
        layer_counts.append(len(states))

    # Close bottom k to top k, then each connected component is one loop.
    bracket = defaultdict(int)
    for partition, polynomial in states.items():
        parent = list(range(2 * n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            a, b = find(a), find(b)
            if a != b:
                parent[b] = a

        for a in range(2 * n):
            for b in range(a):
                if partition[a] == partition[b]:
                    union(a, b)
        for k in range(n):
            union(k, n + k)
        components = len({find(k) for k in range(2 * n)})
        factor = {0: 1}
        for _ in range(components):
            factor = multiply_delta(factor)
        for exponent, coefficient in polynomial.items():
            for delta_exp, delta_coeff in factor.items():
                bracket[exponent + delta_exp] += coefficient * delta_coeff

    return ({e: c for e, c in bracket.items() if c},
            max(layer_counts), layer_counts)


def main():
    positive = BASE4 + ((3, 1),)
    negative = BASE4 + ((3, -1),)
    base_bracket, base_peak, base_layers = exact_closure_bracket(4, BASE4)
    assert len(base_bracket) > 0
    results = {}
    for name, word, shift in (
        ("positive", positive, 3),
        ("negative", negative, -3),
    ):
        expected = shift_poly(base_bracket, shift, -1)
        cut_peaks, cut_matches = [], []
        for cut in range(len(word)):
            rotated = word[cut:] + word[:cut]
            bracket, peak, _ = exact_closure_bracket(5, rotated)
            cut_peaks.append(peak)
            cut_matches.append(bracket == expected)
        histogram = Counter(cut_peaks)
        assert all(cut_matches)
        assert histogram == Counter({28: 7, 37: 3, 41: 2, 42: 5})
        results[name] = {
            "word_length": len(word),
            "expected_markov_factor": "-A^3" if shift == 3 else "-A^(-3)",
            "cyclic_cuts": len(word),
            "exact_bracket_matches_expected_factor_for_every_cut": sum(cut_matches),
            "cut_peak_live_state_sequence": cut_peaks,
            "cut_peak_histogram": {str(k): v for k, v in sorted(histogram.items())},
            "maximum_over_cyclic_cuts": max(cut_peaks),
        }

    # The 4-strand base has peak 14 on every cyclic cut.
    base_cut_peaks = [
        exact_closure_bracket(4, BASE4[k:] + BASE4[:k])[1]
        for k in range(len(BASE4))
    ]
    assert set(base_cut_peaks) == {14}

    payload = {
        "stage": 494,
        "status": "both_markov_stabilizations_exact_bracket_and_cyclic_width_verified",
        "base_four_strand": {
            "word_length": len(BASE4),
            "writhe": sum(sign for _, sign in BASE4),
            "closure_bracket_laurent": {str(e): c for e, c in sorted(base_bracket.items())},
            "cyclic_cut_peak_sequence": base_cut_peaks,
            "cyclic_cut_peak_histogram": {"14": len(base_cut_peaks)},
        },
        "five_strand_markov_stabilizations": results,
        "conclusion": [
            "Both beta sigma_4 and beta sigma_4^{-1} have closures whose exact Kauffman brackets equal the four-strand base bracket multiplied by the expected Markov factor -A^3 and -A^(-3), respectively.",
            "The equality holds for all 17 cyclic cuts of each stabilized word.",
            "For either stabilization, five cyclic cuts attain the full 42-state five-strand connectivity ceiling; the maximum over cyclic cuts is 42.",
            "The four-strand base has peak 14 on all 16 cyclic cuts. Thus the maximum live-connectivity width changes from 14 to 42 under Markov stabilization of this same closure."
        ],
        "scope_limitations": [
            "The exact bracket factor verifies the standard bracket behavior under Markov stabilization; it does not identify the link type independently of the starting four-strand closure.",
            "The width statement concerns this frontier DP and the maximum over cyclic cuts, not a topological invariant.",
            "This does not minimize width over all Markov-equivalent presentations."
        ],
        "verifier": "scripts/borromean_stage494_markov_stabilization_bracket_width.py"
    }
    out = ROOT / "certificados/borromean_stage494_markov_stabilization_bracket_width.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    print("base 4-strand peak:", set(base_cut_peaks))
    print("positive Markov:", results["positive"])
    print("negative Markov:", results["negative"])
    print("Stage 494: PASS")


if __name__ == "__main__":
    main()
