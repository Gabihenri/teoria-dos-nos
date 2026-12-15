#!/usr/bin/env python3
"""Stage 352: exhaustive A5 search with inner order-three equivariance.

Final deterministic CI regeneration includes the twisted H1 certificate.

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


def twisted_cohomology(tau, A5):
    """Enumerate H^1(C3,A5) for alpha=Ad_tau by twisted cocycles/orbits."""
    tau_inv = inv(tau)
    tau2 = mul(tau, tau)
    def alpha(x):
        return mul(mul(tau, x), tau_inv)
    def alpha2(x):
        return mul(mul(tau2, x), inv(tau2))
    cocycles = []
    for g in A5:
        norm = mul(mul(g, alpha(g)), alpha2(g))
        if norm == ID:
            cocycles.append(g)
    unseen = set(cocycles)
    orbit_sizes = []
    while unseen:
        representative = next(iter(unseen))
        orbit = {mul(mul(inv(h), representative), alpha(h)) for h in A5}
        assert orbit <= set(cocycles)
        orbit_sizes.append(len(orbit))
        unseen -= orbit
    orbit_sizes.sort()
    return len(cocycles), orbit_sizes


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

    h1_checks = {}
    for tau in order3:
        cocycle_count, orbit_sizes = twisted_cohomology(tau, A5)
        assert cocycle_count == 21 and orbit_sizes == [1, 20]
        h1_checks["cocycle_count"] = cocycle_count
        h1_checks["twisted_conjugacy_orbit_sizes"] = orbit_sizes
        h1_checks["H1_class_count"] = len(orbit_sizes)
        h1_checks["nontrivial_class_representative"] = list(inv(tau))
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

    assert relator_assignments == 15060
    assert candidates == 420
    assert K_image_distribution == {
        "order_1_nonabelian_false": 140,
        "order_3_nonabelian_false": 40,
        "order_60_nonabelian_true": 240
    }
    assert len(nonabelian_examples) == 240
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
        "quotient_nonabelian_cohomology": {
            "target": "A5",
            "action": "conjugation by tau, tau of order 3",
            "computed_for_all_20_tau": h1_checks,
            "result": "H1(C3,A5) has exactly two twisted-conjugacy classes",
            "nontrivial_cocycle": "g=tau^-1; then g*alpha(g)*alpha^2(g)=1",
            "nontriviality_reason": "For a coboundary g=h^-1*alpha(h), g*tau=h^-1*tau*h has order 3; for g=tau^-1, g*tau=1, so it cannot be a coboundary."
        },
        "nonabelian_examples": nonabelian_examples,
        "checks": {
            "all_A5_elements_enumerated": len(A5) == 60,
            "all_order_three_elements_enumerated": len(order3) == 20,
            "both_ambient_relators_checked": True,
            "equivariance_checked_on_generating_set": True,
            "all_nine_Schreier_generators_used": len(schreier) == 9,
            "subgroup_closure_exact": True,
            "commutativity_test_exhaustive_inside_each_image": True,
            "twisted_cocycle_and_orbit_enumeration_exact": True,
            "all_20_order_three_actions_have_two_H1_classes": True
        },
        "interpretation": [
            "The search is exhaustive for homomorphisms G -> A5 and inner actions induced by conjugation by an order-three element.",
            "Every reported K-image is computed from the nine Schreier generators, not inferred from the ambient image.",
            "The quotient A5 has a nontrivial H1 class for each order-three inner action.",
            "This quotient class is not automatically known to lift to a cocycle in K.",
            "If no nonabelian image occurs, this is only a negative result for this target and this action type.",
            "It does not prove H1(C3,K)=1 or determine singular link components."
        ],
        "scope_limits": [
            "Only the target A5 is considered.",
            "Every order-three automorphism of A5 is inner because Out(A5) is C2 and has no element of order 3; no other finite target is covered.",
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
