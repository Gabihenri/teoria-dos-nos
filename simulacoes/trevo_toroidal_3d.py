#!/usr/bin/env python3
"""Visualização 3D do nó toroidal T(2,3), com toro de suporte e projeção.

A figura é ilustrativa: não simula preenchimento de Dehn nem certifica isotopia.
"""
from __future__ import annotations
import argparse
import numpy as np
import matplotlib.pyplot as plt


def trefoil(t: np.ndarray, major: float = 2.0, minor: float = 1.0):
    radial = major + minor * np.cos(3 * t)
    return radial * np.cos(2 * t), radial * np.sin(2 * t), minor * np.sin(3 * t)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="trevo-toroidal-3d.png")
    parser.add_argument("--samples", type=int, default=1600)
    args = parser.parse_args()
    if args.samples < 100:
        raise SystemExit("--samples deve ser >= 100")

    t = np.linspace(0, 2 * np.pi, args.samples, endpoint=True)
    x, y, z = trefoil(t)
    u = np.linspace(0, 2 * np.pi, 90)
    v = np.linspace(0, 2 * np.pi, 45)
    U, V = np.meshgrid(u, v)
    R, r = 2.0, 1.0
    X = (R + r * np.cos(V)) * np.cos(U)
    Y = (R + r * np.cos(V)) * np.sin(U)
    Z = r * np.sin(V)

    fig = plt.figure(figsize=(13, 6))
    ax = fig.add_subplot(121, projection="3d")
    ax.plot_surface(X, Y, Z, alpha=0.13, linewidth=0, antialiased=True)
    ax.plot(x, y, z, linewidth=2.2)
    ax.set_title(r"Trevo toroidal $T(2,3)$")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_zlabel("z")
    ax.set_box_aspect((1, 1, 0.55))
    ax.view_init(elev=24, azim=38)

    projection = fig.add_subplot(122)
    projection.plot(x, y, linewidth=1.8)
    projection.set_title("Projeção no plano xy")
    projection.set_xlabel("x")
    projection.set_ylabel("y")
    projection.set_aspect("equal", adjustable="datalim")
    projection.grid(True, alpha=0.25)

    fig.suptitle("Modelo paramétrico — visualização, não prova topológica")
    fig.tight_layout()
    fig.savefig(args.output, dpi=220, bbox_inches="tight")
    print(f"Figura salva em: {args.output}")
    print(f"Amostras da curva: {args.samples}")


if __name__ == "__main__":
    main()
