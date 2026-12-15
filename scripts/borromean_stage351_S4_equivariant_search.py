#!/usr/bin/env python3
"""Stage 351: exhaustive S4 search for equivariant representations of G.

Enumerate every assignment of the three ambient generators to S4 and every
nonidentity order-three tau in S4. Keep assignments satisfying both ambient
relators and rho(sigma(x)) = tau rho(x) tau^-1 on each generator.
Then compute rho(K) from the nine Schreier generators and test whether it is
nonabelian. This is exhaustive for inner order-three actions on S4 only.
"""
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AMBIENT = ROOT / "certificados/borromean_stage340_explicit_normal_closure_sigma.json"
KERNEL = ROOT / "certificados/borromean_stage342_reidemeister_schreier_kernel.json"
OUT = ROOT / "certificados/borromean_stage351_S4_equivariant_search.json"
ID = (0, 1, 2, 3)


def mul(p, q):
    return tuple(p[q[i]] for i in range(4))


def inv(p):
    out = [0] * 4
    for i, x in enumerate(p):
        out[x] = i
    return tuple(out)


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
    sigma = {
        "g68": [["g68", -1], ["g665", 1], ["g668", 1]],
        "g665": [["g68", -1], ["g665", 1]],
        "g668": [["g665", -1]],
    }
    schreier = kernel["kernel_presentation"]["generators"]
    names = ambient["presentation"]["generators"]

    S4 = list(itertools.permutations(range(4)))
    order3 = [t for t in S4 if t != ID and mul(mul(t, t), t) == ID]
    assert len(S4) == 24 and len(order3) == 8

    candidates = 0
    K_image_distribution = {}
    nonabelian_examples = []
    relator_assignments = 0
    for images in itertools.product(S4, repeat=3):
        rho = dict(zip(names, images))
        if any(evaluate(word, rho) != ID for word in relators.values()):
            continue
        relator_assignments += 1
        for tau in order3:
            alpha = lambda x: mul(mul(tau, x), inv(tau))
            if not all(evaluate(sigma[name], rho)
                       == alpha(rho[name]) for name in names):
                continue
            candidates += 1
            K_generators = [evaluate(word, rho)
                            for word in schreier.values()]
            H = subgroup(K_generators)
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

    assert candidates == 48
    assert K_image_distribution == {
        "order_1_nonabelian_false": 32,
        "order_3_nonabelian_false": 16
    }
    assert not nonabelian_examples
    payload = {
        "stage": 351,
        "status": "no_nonabelian_K_image_in_inner_equivariant_S4_search",
        "ambient_target": "S4",
        "enumeration": {
            "all_assignments": len(S4) ** 3,
            "nonidentity_order_three_tau": len(order3),
            "ambient_relator_satisfying_assignments": relator_assignments,
            "equivariant_pairs_rho_tau": candidates,
            "equivariance_condition": "rho(sigma(x)) = tau rho(x) tau^-1 for each ambient generator x"
        },
        "K_image_distribution": K_image_distribution,
        "nonabelian_K_images": nonabelian_examples,
        "checks": {
            "all_S4_permutations_enumerated": True,
            "all_order_three_inner_automorphisms_enumerated": True,
            "both_ambient_relators_checked": True,
            "equivariance_checked_on_generating_set": True,
            "Schreier_generators_used_to_compute_K_image": 9,
            "subgroup_closure_exact": True,
            "commutativity_test_exhaustive_inside_each_image": True
        },
        "interpretation": [
            "No equivariant representation of this specified form into S4 has a nonabelian image of K.",
            "Every enumerated K-image is trivial or cyclic of order three.",
            "This is a complete negative result for inner order-three actions on S4, not for arbitrary finite groups or arbitrary automorphisms.",
            "It does not prove H1(C3,K)=1."
        ],
        "scope_limits": [
            "Only target S4 is considered.",
            "The C3-action on S4 is restricted to conjugation by a nonidentity element of order three.",
            "Outer order-three automorphisms and other finite targets are not covered.",
            "No conclusion about singular link components is established."
        ],
        "verifier": "scripts/borromean_stage351_S4_equivariant_search.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("All S4 assignments:", len(S4) ** 3)
    print("Relator-satisfying ambient assignments:", relator_assignments)
    print("Equivariant pairs:", candidates)
    print("K-image distribution:", K_image_distribution)
    print("Nonabelian K-images:", len(nonabelian_examples))


if __name__ == "__main__":
    main()
