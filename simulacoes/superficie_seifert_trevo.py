#!/usr/bin/env python3
"""Auditoria combinatória do ribbon graph da superfície de Seifert do trevo.

O programa verifica a estrutura abstrata (dois discos, três bandas,
uma componente de fronteira, chi=-1 e gênero 1). Não constrói um
embedding da superfície em R^3 e não certifica isotopia de um nó.
"""
from __future__ import annotations

import argparse
from typing import Dict, Iterable, List


def compose(f: Dict[int, int], g: Dict[int, int]) -> Dict[int, int]:
    """Composição f o g: (f o g)(x) = f(g(x))."""
    return {x: f[g[x]] for x in g}


def cycles(permutation: Dict[int, int]) -> List[List[int]]:
    unseen = set(permutation)
    result: List[List[int]] = []
    while unseen:
        start = min(unseen)
        cycle = []
        x = start
        while x in unseen:
            unseen.remove(x)
            cycle.append(x)
            x = permutation[x]
        if x != start:
            raise ValueError("A aplicação fornecida não é uma permutação.")
        result.append(cycle)
    return result


def audit() -> dict:
    darts = set(range(6))
    alpha = {0: 3, 3: 0, 1: 4, 4: 1, 2: 5, 5: 2}
    sigma = {0: 1, 1: 2, 2: 0, 3: 4, 4: 5, 5: 3}
    assert set(alpha) == darts and set(sigma) == darts
    assert all(alpha[alpha[x]] == x and alpha[x] != x for x in darts)
    assert len(cycles(alpha)) == 3
    assert len(cycles(sigma)) == 2

    phi = compose(sigma, alpha)
    boundary_cycles = cycles(phi)
    vertices, edges = len(cycles(sigma)), len(cycles(alpha))
    chi = vertices - edges
    boundary_components = len(boundary_cycles)
    numerator = 2 - boundary_components - chi
    assert numerator % 2 == 0
    genus = numerator // 2

    assert vertices == 2
    assert edges == 3
    assert boundary_components == 1
    assert chi == -1
    assert genus == 1

    return {
        "alpha_cycles": cycles(alpha),
        "sigma_cycles": cycles(sigma),
        "boundary_cycles": boundary_cycles,
        "vertices": vertices,
        "edges": edges,
        "chi": chi,
        "boundary_components": boundary_components,
        "genus": genus,
    }


def plot_graph(output: str) -> None:
    try:
        import matplotlib.pyplot as plt
    except ImportError as exc:
        raise SystemExit("Para --plot, instale matplotlib: pip install matplotlib") from exc

    # Esquema do grafo theta: não representa a superfície nem o nó fronteira.
    fig, ax = plt.subplots(figsize=(8, 4.8))
    left, right = (0.0, 0.0), (4.0, 0.0)
    ax.scatter([left[0], right[0]], [left[1], right[1]], s=170, zorder=3)
    ax.text(left[0], -0.35, r"$D_0$", ha="center", fontsize=12)
    ax.text(right[0], -0.35, r"$D_1$", ha="center", fontsize=12)
    import numpy as np
    t = np.linspace(0, 1, 200)
    for i, height in enumerate((1.0, 0.0, -1.0), start=1):
        x = 4 * t
        y = height * np.sin(np.pi * t)
        ax.plot(x, y, linewidth=2)
        ax.text(2.0, height * 0.95 + (0.12 if height >= 0 else -0.2),
                f"$B_{i-1}$", ha="center")
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Grafo de Seifert: dois discos ligados por três bandas")
    fig.tight_layout()
    fig.savefig(output, dpi=180, bbox_inches="tight")
    print(f"Esquema salvo em: {output}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--plot", action="store_true",
                        help="gera esquema do grafo ribbon (não é embedding 3D)")
    parser.add_argument("--output", default="grafo-seifert-trevo.png")
    args = parser.parse_args()

    data = audit()
    print("AUDITORIA COMBINATÓRIA — SUPERFÍCIE DE SEIFERT DO TREVO")
    print(f"sigma (discos): {data['sigma_cycles']}")
    print(f"alpha (bandas): {data['alpha_cycles']}")
    print(f"phi (fronteira): {data['boundary_cycles']}")
    print(f"V={data['vertices']}; E={data['edges']}; chi={data['chi']}")
    print(f"b={data['boundary_components']}; gênero={data['genus']}")
    print("RESULTADO: PASSOU (modelo ribbon abstrato).")
    if args.plot:
        plot_graph(args.output)


if __name__ == "__main__":
    main()
