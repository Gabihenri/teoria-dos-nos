#!/usr/bin/env python3
"""Generate approved light cover and matching back cover from the T(2,3) parametrization.

r(t)=2+cos(3t); x=r cos(2t); y=r sin(2t); z=sin(3t), 0<=t<2pi.
The polygonal curve is a deterministic sample of the exact parametrization.
No hand-drawn or AI-generated knot geometry is used.
"""
from math import cos, sin, pi
from pathlib import Path

N = 2400
pts = []
for i in range(N + 1):
    t = 2*pi*i/N
    r = 2 + cos(3*t)
    x, y, z = r*cos(2*t), r*sin(2*t), sin(3*t)
    # Orthographic projection, with generous safe margins.
    X = 600 + 102*x + 30*y
    Y = 730 - 102*z - 30*y
    pts.append(f"{X:.3f},{Y:.3f}")
poly = " ".join(pts)
equation = "r(t)=2+cos(3t); x=r cos(2t); y=r sin(2t); z=sin(3t)"
front = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="2700" viewBox="0 0 1800 2700">
<title>Knots and Links — approved light cover</title>
<desc>Light ivory cover. A polygonal projection of the trefoil T(2,3), sampled from r(t)=2+cos(3t), x=r cos(2t), y=r sin(2t), z=sin(3t), appears centrally. Title, subtitle, author and equation are centered within safe margins.</desc>
<metadata>Mathematical construction; N=2400 equal parameter intervals; exact parametrization: {equation}; 0&lt;=t&lt;2pi.</metadata>
<rect width="1800" height="2700" fill="#fbf8f0"/>
<rect x="90" y="90" width="1620" height="2520" fill="none" stroke="#527d78" stroke-width="5"/>
<text x="900" y="330" text-anchor="middle" fill="#142b45" font-family="Georgia,serif" font-size="116" letter-spacing="2">Knots and Links</text>
<path d="M270 405H1530" stroke="#527d78" stroke-width="6"/>
<text x="900" y="510" text-anchor="middle" fill="#263f59" font-family="Georgia,serif" font-size="48">Topological Foundations, Classical Invariants,</text>
<text x="900" y="575" text-anchor="middle" fill="#263f59" font-family="Georgia,serif" font-size="48">and Whitehead Torsion</text>
<polyline points="{poly}" fill="none" stroke="#183b50" stroke-width="23" stroke-linecap="round" stroke-linejoin="round"/>
<text x="900" y="1100" text-anchor="middle" fill="#263f59" font-family="Georgia,serif" font-size="32">Trefoil T(2,3), polygonal rendering of the parametrized curve</text>
<text x="900" y="1170" text-anchor="middle" fill="#263f59" font-family="Georgia,serif" font-size="30">{equation}</text>
<text x="900" y="1225" text-anchor="middle" fill="#263f59" font-family="Georgia,serif" font-size="28">0 ≤ t &lt; 2π</text>
<path d="M270 2390H1530" stroke="#527d78" stroke-width="6"/>
<text x="900" y="2490" text-anchor="middle" fill="#142b45" font-family="Georgia,serif" font-size="48">Leandro Sabino dos Santos</text>
</svg>'''
back = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="2700" viewBox="0 0 1800 2700">
<title>Knots and Links — back cover</title>
<desc>Matching light ivory back cover with restrained typography and a short bilingual-free English description of the volume, without decorative knot imagery.</desc>
<rect width="1800" height="2700" fill="#fbf8f0"/>
<rect x="90" y="90" width="1620" height="2520" fill="none" stroke="#527d78" stroke-width="5"/>
<path d="M270 340H1530" stroke="#527d78" stroke-width="6"/>
<text x="300" y="500" fill="#142b45" font-family="Georgia,serif" font-size="54">About this volume</text>
<text x="300" y="620" fill="#263f59" font-family="Georgia,serif" font-size="34">An introduction to knots and links through diagrammatic</text>
<text x="300" y="675" fill="#263f59" font-family="Georgia,serif" font-size="34">topology, classical invariants, surfaces, surgery, and</text>
<text x="300" y="730" fill="#263f59" font-family="Georgia,serif" font-size="34">selected algebraic structures. Statements are presented</text>
<text x="300" y="785" fill="#263f59" font-family="Georgia,serif" font-size="34">with explicit scope, hypotheses, and open limitations.</text>
<path d="M300 900H1500" stroke="#527d78" stroke-width="3"/>
<text x="300" y="1040" fill="#142b45" font-family="Georgia,serif" font-size="42">Mathematical figure on the front cover</text>
<text x="300" y="1120" fill="#263f59" font-family="Georgia,serif" font-size="29">{equation}</text>
<text x="300" y="1175" fill="#263f59" font-family="Georgia,serif" font-size="29">with 2400 equal parameter intervals.</text>
<text x="300" y="2420" fill="#142b45" font-family="Georgia,serif" font-size="38">Leandro Sabino dos Santos</text>
</svg>'''
Path("docs/livro-volume-I/cover-approved-light.svg").write_text(front)
Path("docs/livro-volume-I/back-cover-approved-light.svg").write_text(back)
