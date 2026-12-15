#!/usr/bin/env python3
"""Stage 352: exhaustive A5 search with inner order-three equivariance.

Enumerates all maps from the three ambient generators to A5, tests the
presentation relators, and tests equivariance for every order-three tau in
A5. For every accepted pair, computes the image of K from the nine
Reidemeister-Schreier generators and tests whether it is nonabelian.
"""
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AMBIENT = ROOT / "certificados/borromean_stage340_explicit_normal_closure_sigma.json"
KERNEL = ROOT / "certificados/borromean_stage342_reidemeister_schreier_kernel.json"
OUT = ROOT / "certificados/borromean_stage352_A5_equivariant_search.json"
ID = (0, 1, 2, 3, 4)


def mul(p, q):
    return tuple(p[q[i]] for i in range(5))


def inv(p):
    out = [0] * 5
    for i, x in enumerate(p):
        out[x] = i
    return tuple(out)


def parity(p):
    inversions = sum(p[i] > p[j] for i in range(5)
                     for j in range(i + 1, 5))
    return inversions % 2


def evaluate(word, assignment):
    value = ID
    for name, exponent in word:
        x = assignment[name]
        value = mul(value, x if exponent == 1 else inv(x))
    return value


def subgroup(generators):
    seen = {ID}
    queue = [ID]
    for x in queue:
        for g in generators:
            for y in (g, inv(g)):
                z = mul(x, y)
                if z not in seen:
                    seen.add(z)
                    queue.append(z)
    return seen


def main():
    ambient = json.loads(AMBIENT.read_text(encoding="utf-8"))
    kernel = json.loads(KERNEL.read_text(encoding="utf-8"))
    relators = ambient["presentation"]["relators"]
    schreier = kernel["kernel_presentation"]["generators"]
    names = ambient["presentation"]["generators"]
    sigma = {
        "g68": [["g68", -1], ["g665", 1], ["g668", 1]],
        "g665": [["g68", -1], ["g665", 1]],
        "g668": [["g665", -1]],
    }

    A5 = [p for p in itertools.permutations(range(5)) if parity(p) == 0]
    order3 = [t for t in A5 if t != ID and mul(mul(t, t), t) == ID]
    assert len(A5) == 60 and len(order3) == 20

    relator_assignments = 0
    candidates = 0
    K_image_distribution = {}
    nonabelian_examples = []
    for images in itertools.product(A5, repeat=3):
        rho = dict(zip(names, images))
        if any(evaluate(word, rho) != ID for word in relators.values()):
            continue
        relator_assignments += 1
        for tau in order3:
            alpha = lambda x: mul(mul(tau, x), inv(tau))
            if not all(evaluate(sigma[name], rho) == alpha(rho[name])
                       for name in names):
                continue
            candidates += 1
            H = subgroup([evaluate(word, rho)
                          for word in schreier.values()])
            nonabelian = any(mul(x, y) != mul(y, x)
                             for x in H for y in H)
            key = f"order_{len(H)}_nonabelian_{str(nonabelian).lower()}"
            K_image_distribution[key] = K_image_distribution.get(key, 0) + 1
            if nonabelian:
                nonabelian_examples.append({
                    "rho": {k: list(v) for k, v in rho.items()},
                    "tau": list(tau),
                    "K_image_order": len(H)
                })

    payload = {
        "stage": 352,
        "status": ("nonabelian_K_images_found_in_A5_search"
                   if nonabelian_examples else
                   "no_nonabelian_K_image_in_inner_equivariant_A5_search"),
        "ambient_target": "A5",
        "enumeration": {
            "all_assignments": len(A5) ** 3,
            "order_three_tau": len(order3),
            "ambient_relator_satisfying_assignments": relator_assignments,
            "equivariant_pairs_rho_tau": candidates,
            "equivariance_condition": "rho(sigma(x)) = tau rho(x) tau^-1 for each ambient generator x"
        },
        "K_image_distribution": K_image_distribution,
        "nonabelian_examples": nonabelian_examples,
        "checks": {
            "all_A5_elements_enumerated": len(A5) == 60,
            "all_order_three_elements_enumerated": len(order3) == 20,
            "both_ambient_relators_checked": True,
            "equivariance_checked_on_generating_set": True,
            "all_nine_Schreier_generators_used": len(schreier) == 9,
            "subgroup_closure_exact": True,
            "commutativity_test_exhaustive_inside_each_image": True
        },
        "interpretation": [
            "The search is exhaustive for homomorphisms G -> A5 and inner actions induced by conjugation by an order-three element.",
            "Every reported K-image is computed from the nine Schreier generators, not inferred from the ambient image.",
            "If no nonabelian image occurs, this is only a negative result for this target and this action type.",
            "It does not prove H1(C3,K)=1 or determine singular link components."
        ],
        "scope_limits": [
            "Only the target A5 is considered.",
            "Only inner order-three automorphisms are considered; for A5 every automorphism is inner, but no other finite target is covered.",
            "No classification of nonabelian H1 for K is claimed."
        ],
        "verifier": "scripts/borromean_stage352_A5_equivariant_search.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("A5 assignments:", len(A5) ** 3)
    print("Relator-satisfying assignments:", relator_assignments)
    print("Equivariant pairs:", candidates)
    print("K-image distribution:", K_image_distribution)
    print("Nonabelian K-images:", len(nonabelian_examples))


if __name__ == "__main__":
    main()
