#!/usr/bin/env python3
"""Stage 460: exact Kauffman-bracket state sum for closed braid diagrams."""
from __future__ import annotations
from itertools import product
import json
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
A = sp.symbols("A")
DELTA = -A**2 - A**-2


class UnionFind:
    def __init__(self, size: int):
        self.parent = list(range(size))
        self.rank = [0] * size

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> None:
        x, y = self.find(x), self.find(y)
        if x == y:
            return
        if self.rank[x] < self.rank[y]:
            x, y = y, x
        self.parent[y] = x
        if self.rank[x] == self.rank[y]:
            self.rank[x] += 1

    def components(self) -> int:
        return len({self.find(i) for i in range(len(self.parent))})


def crossing_terms(sign: int):
    if sign == 1:
        return ((A, "I"), (A**-1, "E"))
    if sign == -1:
        return ((A**-1, "I"), (A, "E"))
    raise ValueError("Crossing sign must be +1 or -1")


def state_components(strands: int, word, choices) -> int:
    crossings = len(word)
    uf = UnionFind((crossings + 1) * strands)
    for level, ((i, _sign), choice) in enumerate(zip(word, choices)):
        top = level * strands
        bottom = (level + 1) * strands
        for k in range(strands):
            if k not in (i, i + 1):
                uf.union(top + k, bottom + k)
        if choice == "I":
            uf.union(top + i, bottom + i)
            uf.union(top + i + 1, bottom + i + 1)
        elif choice == "E":
            uf.union(top + i, top + i + 1)
            uf.union(bottom + i, bottom + i + 1)
        else:
            raise ValueError(f"Unknown smoothing {choice}")
    for k in range(strands):
        uf.union(k, crossings * strands + k)
    return uf.components()


def bracket_closed_braid(strands: int, word):
    if strands < 1:
        raise ValueError("A braid must have at least one strand")
    for generator, sign in word:
        if not 0 <= generator < strands - 1:
            raise ValueError("Generator index outside braid width")
        if sign not in (-1, 1):
            raise ValueError("Crossing signs must be +/-1")
    total = sp.Integer(0)
    terms = [crossing_terms(sign) for _, sign in word]
    for selected in product(*terms):
        coeff = sp.prod(term[0] for term in selected)
        choices = tuple(term[1] for term in selected)
        circles = state_components(strands, word, choices)
        total += coeff * DELTA**(circles - 1)
    return sp.factor(total)


def writhe(word):
    return sum(sign for _, sign in word)


def jones_closed_braid(strands: int, word):
    bracket = bracket_closed_braid(strands, word)
    normalized = sp.factor((-A**3)**(-writhe(word)) * bracket)
    q = sp.symbols("q")
    return sp.factor(bracket), sp.factor(normalized.subs(A, q**sp.Rational(-1, 4)))


def main():
    unknot_bracket, unknot_jones = jones_closed_braid(1, ())
    hopf_bracket, hopf_jones = jones_closed_braid(2, ((0, 1), (0, 1)))
    trefoil_bracket, trefoil_jones = jones_closed_braid(2, ((0, 1),) * 3)
    mirror_bracket, mirror_jones = jones_closed_braid(2, ((0, -1),) * 3)
    q = sp.symbols("q")
    checks = {
        "unknot_bracket_one": sp.factor(unknot_bracket - 1) == 0,
        "unknot_jones_one": sp.factor(unknot_jones - 1) == 0,
        "positive_hopf_bracket": sp.factor(hopf_bracket - (A**4 + A**-4 + 1)) == 0,
        "positive_trefoil_bracket": sp.factor(trefoil_bracket - (-A**5 - A**-3 + A**-7)) == 0,
        "positive_trefoil_jones": sp.factor(trefoil_jones - (q + q**3 - q**4)) == 0,
        "mirror_trefoil_jones": sp.factor(mirror_jones - (q**-1 + q**-3 - q**-4)) == 0,
        "mirror_substitution": sp.factor(mirror_jones - trefoil_jones.subs(q, q**-1)) == 0,
    }
    assert all(checks.values()), checks
    payload = {
        "stage": 460,
        "status": "exact_state_sum_checks_passed",
        "input_model": "closure of an n-strand braid word [(generator_index, crossing_sign), ...]",
        "algorithm": "enumerate all 2^m smoothing states; union-find counts connected circles after braid closure",
        "bracket": "sum_state A^(#I-#E) * delta^(circles(state)-1), delta=-A^2-A^(-2)",
        "normalization": "(-A^3)^(-writhe) * bracket",
        "Jones_variable": "q=A^(-4)",
        "examples": {
            "unknot": {"braid": "identity on one strand", "bracket": str(unknot_bracket), "Jones": str(unknot_jones)},
            "positive_Hopf": {"braid": "sigma_1^2", "bracket": str(hopf_bracket), "Jones": str(hopf_jones)},
            "positive_trefoil": {"braid": "sigma_1^3", "bracket": str(trefoil_bracket), "Jones": str(trefoil_jones)},
            "mirror_trefoil": {"braid": "sigma_1^(-3)", "bracket": str(mirror_bracket), "Jones": str(mirror_jones)}
        },
        "checks": checks,
        "limitations": [
            "This implementation accepts closed braid presentations, not arbitrary planar knot diagrams.",
            "The state sum is exponential in the number of crossings.",
            "The braid input and crossing signs must describe the intended oriented closure.",
            "No novelty or classification claim is made."
        ],
        "verifier": "scripts/borromean_stage460_jones_state_sum.py"
    }
    (ROOT / "certificados/borromean_stage460_jones_state_sum.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    for key, ok in checks.items():
        print(f"{key}: {'PASS' if ok else 'FAIL'}")
    print("Stage 460: PASS")
    print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
