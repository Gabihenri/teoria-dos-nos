#!/usr/bin/env python3
"""Structural checks for the Volume I editorial dossier."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "docs" / "livro-volume-I"
required = [
    "index.md", "proposal-en.md", "chapter-map-pt.md",
    "submission-checklist.md", "visual-inventory.md",
    "manuscript-standard.md", "author-decisions.md",
    "audit-capitulos-01-06.md", "ch04-translation-audit.md", "production-exports.md", "reidemeister-math-audit.md",
]
for name in required:
    p = BOOK / name
    assert p.is_file() and p.stat().st_size > 500, f"missing/empty editorial file: {p}"

chapter_docs = sorted((ROOT / "docs" / "pesquisa").glob("[0-9][0-9]-*.md"))
assert len(chapter_docs) == 43, f"expected 43 existing numbered chapter docs, found {len(chapter_docs)}"
for n in range(1, 44):
    assert any(p.name.startswith(f"{n:02d}-") for p in chapter_docs), f"missing chapter {n:02d}"

chapter_map = (BOOK / "chapter-map-pt.md").read_text(encoding="utf-8")
assert "Quadrados de Milnor e Mayer" in chapter_map
assert "Reticulados integrais de unidades e índices" in chapter_map
assert "Aplicações de cadeia celulares para espaços lens" in chapter_map
assert "Método reprodutível para torção de Reidemeister e Whitehead" in chapter_map
assert "Caso C15: resultados algébricos e lacuna topológica" in chapter_map
assert "Caso C21 e comparação com C15" in chapter_map
assert "Órbitas aritméticas versus classificação topológica" in chapter_map
assert "Limitações, problemas abertos e protocolos de verificação" in chapter_map
assert "Síntese e direções de pesquisa" in chapter_map
assert "Capítulos 36–43" in chapter_map
rows = {int(x) for x in re.findall(r"^\|\s*(\d{1,2})\s*\|", chapter_map, flags=re.M)}
assert rows == set(range(1, 44)), f"chapter map must explicitly cover 1–43; got {sorted(rows)}"
proposal = (BOOK / "proposal-en.md").read_text(encoding="utf-8")
for n in range(1, 44):
    assert re.search(rf"(?m)^{n}\.\s+\*\*", proposal), f"proposal synopsis missing chapter {n}"
chapter_tex = sorted((ROOT / "latex" / "volume-I" / "chapters").glob("ch[0-9][0-9]-*.tex"))
numbered_chapter_tex = [p for p in chapter_tex if not p.name.startswith("ch05-table-")]
assert len(numbered_chapter_tex) == 43, f"expected 43 numbered LaTeX chapter sources, found {len(numbered_chapter_tex)}"
for n in range(1, 44):
    assert any(p.name.startswith(f"ch{n:02d}-") for p in numbered_chapter_tex), f"missing LaTeX chapter source {n:02d}"
assert "existing latex working source" in proposal.lower(), "proposal must distinguish existing working sources from publisher-ready chapters"

audit = (BOOK / "audit-capitulos-01-06.md").read_text(encoding="utf-8")
for n in range(1, 7):
    assert f"Capítulo {n} —" in audit, f"editorial audit missing chapter {n}"
assert "não pronta" in audit.lower() or "não liberado" in audit.lower(), "audit must not falsely certify sample readiness"
ch4_en = ROOT / "manuscrito" / "en" / "ch04-reidemeister-moves-draft.md"
assert ch4_en.is_file() and ch4_en.stat().st_size > 5000, "missing English working translation of chapter 4"
assert "working english translation" in ch4_en.read_text(encoding="utf-8").lower(), "English draft must be labelled as unreviewed"
assert "*Knotentheorie*" in ch4_en.read_text(encoding="utf-8"), "Reidemeister title spelling not corrected"
ch5_en = ROOT / "manuscrito" / "en" / "ch05-unknot-hopf-link-draft.md"
assert ch5_en.is_file() and ch5_en.stat().st_size > 5000, "missing English working translation of chapter 5"
assert "working english translation" in ch5_en.read_text(encoding="utf-8").lower(), "Chapter 5 draft must be labelled as unreviewed"
ch4_tex = (ROOT / "latex" / "volume-I" / "chapters" / "ch04-reidemeister-moves.tex").read_text(encoding="utf-8")
assert ch4_tex.count(r"\bicaption") >= 3 and ch4_tex.count(r"\alttext") >= 3, "Chapter 4 captions and alt text must remain bilingual/registered"
ch5_tables = (ROOT / "latex" / "volume-I" / "chapters" / "ch05-table-unknot-hopf-unlink.tex").read_text(encoding="utf-8")
assert ch5_tables.count(r"\bicaption") == 2 and ch5_tables.count(r"\alttext") == 2, "Chapter 5 tables require bilingual captions and alt text"
alt_registry = (ROOT / "latex" / "volume-I" / "figures" / "alt-text.md").read_text(encoding="utf-8")
assert "ch05-tab-01-structure" in alt_registry and "ch05-tab-02-polynomials" in alt_registry, "Chapter 5 tables must be in the bilingual alt-text registry"

visuals = (BOOK / "visual-inventory.md").read_text(encoding="utf-8")
assert "não aprovado para publicação" in visuals.lower(), "Reidemeister SVG must remain marked not approved until reviewed"
for path in [
    "diagramas/reidemeister-moves.svg",
    "diagramas/reidemeister-I.svg",
    "diagramas/reidemeister-II.svg",
    "diagramas/reidemeister-III.svg",
    "diagramas/unknot-reidemeister-I.svg",
    "diagramas/hopf-link.svg",
    "diagramas/hopf-group-comparison.svg",
    "figuras/base-meridiana-esfera-puncturada.svg",
]:
    p = ROOT / path
    assert p.is_file(), f"visual asset missing: {path}"
    svg = p.read_text(encoding="utf-8")
    assert "<svg" in svg and "<title" in svg and "<desc" in svg, f"SVG accessibility metadata incomplete: {path}"
    if path == "diagramas/reidemeister-I.svg":
        assert "one continuous immersed arc" in svg and "transverse self-crossing" in svg, "RI SVG must encode a single immersed arc with a transverse double point"
    if path == "diagramas/reidemeister-II.svg":
        assert "two transverse crossings" in svg and "crossing signs are opposite" in svg, "RII SVG must document two transverse crossings with opposite signs"
        assert 'x="330" y="150"' in svg, "RII Before heading must remain above the left-panel arcs"
        assert "M860 300 C1000 300 1140 300 1260 300" in svg and "M860 210 C900 210 900 390 940 390 C1000 390 1000 390 1070 390 C1140 390 1140 390 1200 390 C1240 390 1240 210 1300 210" in svg, "RII right endpoints must remain separated"
    if path == "diagramas/reidemeister-III.svg":
        assert "consistent spatial height order A above B above C" in svg, "RIII SVG must state a consistent total height order"
        assert "triple point occurs only in the intermediate projection" in svg, "RIII SVG must distinguish projected triple point from spatial link"
        assert "M120 430 L330 315 M350 305 L440 255 M460 245 L600 165" in svg and "M120 250 L450 250 L600 275" in svg, "RIII Before panel endpoints must be separated"
        assert "M920 430 L1020 375 M1040 365 L1130 315 M1150 305 L1400 155" in svg and "M920 190 L1240 365 M1260 375 L1400 470" in svg and "M920 370 L1400 370" in svg, "RIII After panel endpoints must be separated while preserving the horizontal overstrand"

index = (BOOK / "index.md").read_text(encoding="utf-8")
assert "43 fontes LaTeX" in index
assert "Capítulo 43" in index
assert "Capítulo 40" in index
assert "Capítulo 39" in index
assert "Capítulo 38" in index
assert "Capítulo 37" in index
assert "Capítulo 36" in index
assert "Capítulo 35" in index
assert "Wh(C15)" in index and "em aberto" in index.lower()
assert "NÃO SUBMETER" in index or "Não enviada" in index
mkdocs = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
assert "Livro — Volume I:" in mkdocs and "livro-volume-I/index.md" in mkdocs
assert "audit-capitulos-01-06.md" in mkdocs and "ch04-translation-audit.md" in mkdocs
assert "35-quadrados-de-milnor-mayer-vietoris-k-teoria.md" in mkdocs
assert "36-reticulados-integrais-unidades-indices.md" in mkdocs
assert "37-aplicacoes-cadeia-celulares-espacos-lens.md" in mkdocs
assert "38-metodo-reprodutivel-torcao-reidemeister-whitehead.md" in mkdocs
assert "39-caso-c15-resultados-algebricos-lacuna-topologica.md" in mkdocs
assert "40-caso-c21-torcao-whitehead-comparacao-c15.md" in mkdocs
assert "41-orbitas-aritmeticas-classificacao-topologica-limites.md" in mkdocs
assert "42-limitacoes-problemas-abertos-protocolos-verificacao.md" in mkdocs
assert "43-sintese-volume-I-direcoes-pesquisa.md" in mkdocs
pages = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
assert "site/livro-volume-I/index.html" in pages
assert "site/livro-volume-I/proposal-en/index.html" in pages
assert "site/livro-volume-I/audit-capitulos-01-06/index.html" in pages
readme = (ROOT / "README.md").read_text(encoding="utf-8")
assert "docs/livro-volume-I/index.md" in readme
master = (ROOT / "indice-mestre.md").read_text(encoding="utf-8")
assert "Frente editorial prioritária — Livro, Volume I" in master

print("PASS: 9 editorial dossier files exist and are non-empty, including the chapter 1–6 and chapter 4 translation audits.")
print("PASS: English working translations for Chapters 4 and 5 are present and marked unreviewed.")
print("PASS: 43 numbered LaTeX chapter sources exist; Chapter 4 and Chapter 5 bilingual captions and alt-text registrations are checked.")
print("PASS: 43 numbered chapter documents verified; chapter map and proposal cover 1–43.")
geometry_script = ROOT / "verificadores" / "reidemeister_diagram_geometry.py"
assert geometry_script.is_file(), "missing Reidemeister geometry audit script"
export_script = ROOT / "scripts" / "export_reidemeister_production.sh"
assert export_script.is_file(), "missing PDF/EPS export script"
print("PASS: eight known SVG assets exist; RI/RII/RIII declarations, corrected RII layout, and separated RIII endpoints are checked.")
print("PASS: MkDocs navigation, Pages deployment checks, README and master index include the book dossier.")
print("LIMIT: checks are structural only; they do not validate mathematical correctness, translation quality, publisher acceptance, rights clearance or external peer review.")
