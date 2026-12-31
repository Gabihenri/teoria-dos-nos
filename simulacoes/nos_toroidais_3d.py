#!/usr/bin/env python3
"""Visualização de nós toroidais T(p,q) e gráfico da fórmula de gênero.

A figura 3D mostra o nó sobre o toro de suporte. Não constrói a superfície
de Seifert nem certifica minimalidade do gênero.
"""
from __future__ import annotations
import argparse
from math import gcd
import numpy as np
import matplotlib.pyplot as plt


def torus_knot(p: int, q: int, t: np.ndarray, major: float = 2.0, minor: float = 0.7):
    radial = major + minor * np.cos(q * t)
    return radial * np.cos(p * t), radial * np.sin(p * t), minor * np.sin(q * t)


def plot_knot(p: int, q: int, output: str, samples: int = 2400) -> None:
    if p < 2 or q < 2 or gcd(p, q) != 1:
        raise ValueError("p e q devem ser inteiros >=2 e coprimos (nó, não enlace).")
    t = np.linspace(0, 2 * np.pi, samples)
    x, y, z = torus_knot(p, q, t)

    u = np.linspace(0, 2 * np.pi, 100)
    v = np.linspace(0, 2 * np.pi, 48)
    U, V = np.meshgrid(u, v)
    R, r = 2.0, 0.7
    X = (R + r * np.cos(V)) * np.cos(U)
    Y = (R + r * np.cos(V)) * np.sin(U)
    Z = r * np.sin(V)

    fig = plt.figure(figsize=(12, 6))
    ax = fig.add_subplot(121, projection="3d")
    ax.plot_surface(X, Y, Z, alpha=0.12, linewidth=0)
    ax.plot(x, y, z, linewidth=2.1)
    ax.set_title(f"Toroidal T({p},{q})")
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
    ax.set_box_aspect((1, 1, 0.55))
    ax.view_init(elev=24, azim=38)

    proj = fig.add_subplot(122)
    proj.plot(x, y, linewidth=1.6)
    proj.set_title("Projeção no plano xy")
    proj.set_xlabel("x"); proj.set_ylabel("y")
    proj.set_aspect("equal", adjustable="datalim")
    proj.grid(True, alpha=0.25)
    fig.suptitle(f"g da superfície de Seifert construída = {(p-1)*(q-1)//2}")
    fig.tight_layout()
    fig.savefig(output, dpi=220, bbox_inches="tight")
    print(f"Salvo: {output}")
    print(f"círculos={p}; bandas={q*(p-1)}; chi={p-q*(p-1)}; g={(p-1)*(q-1)//2}")


def plot_genus(max_p: int, max_q: int, output: str = "torus-knot-genus.png") -> None:
    if max_p < 2 or max_q < 2:
        raise ValueError("max-p e max-q devem ser >=2")
    values = []
    for p in range(2, max_p + 1):
        for q in range(p + 1, max_q + 1):
            if gcd(p, q) == 1:
                values.append((p, q, (p - 1) * (q - 1) // 2))
    fig, ax = plt.subplots(figsize=(9, 5))
    for p in sorted({row[0] for row in values}):
        rows = [(q, g) for pp, q, g in values if pp == p]
        ax.plot([q for q, _ in rows], [g for _, g in rows], marker="o", label=f"p={p}")
    ax.set_xlabel("q")
    ax.set_ylabel("g(T(p,q))")
    ax.set_title("Gênero dos nós toroidais — fórmula clássica")
    ax.grid(True, alpha=0.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output, dpi=220, bbox_inches="tight")
    print(f"Gráfico salvo: {output}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--p", type=int, default=2)
    parser.add_argument("--q", type=int, default=3)
    parser.add_argument("--output", default="torus-knot-3d.png")
    parser.add_argument("--samples", type=int, default=2400)
    parser.add_argument("--plot-genus", action="store_true")
    parser.add_argument("--max-p", type=int, default=8)
    parser.add_argument("--max-q", type=int, default=12)
    args = parser.parse_args()
    if args.plot_genus:
        plot_genus(args.max_p, args.max_q)
    else:
        plot_knot(args.p, args.q, args.output, args.samples)


if __name__ == "__main__":
    main()
