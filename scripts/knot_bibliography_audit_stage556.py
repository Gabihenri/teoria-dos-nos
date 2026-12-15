#!/usr/bin/env python3
"""Stage 556: local documentary audit for core knot-theory references."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BIB = (ROOT / "bibliografia" / "README.md").read_text(encoding="utf-8")
DIARY = (ROOT / "diario_de_pesquisa" / "etapa-556-auditoria-bibliografica-formal-2026-12-15.md").read_text(encoding="utf-8")

REQUIRED = {
    "Reidemeister 1932": "10.1007/978-3-642-65616-3",
    "Alexander-Briggs": "10.2307/1968399",
    "Alexander polynomial 1928": "10.2307/1989123",
    "Fox 1953": "10.2307/1969736",
    "Jones 1985": "10.1090/S0273-0979-1985-15304-2",
    "Kauffman 1987": "10.1016/0040-9383(87)90009-7",
    "Moser 1971": "10.2140/pjm.1971.38.737",
}
for label, doi in REQUIRED.items():
    assert doi in BIB, f"Missing bibliography DOI: {label} ({doi})"
    assert doi in DIARY, f"Missing diary DOI: {label} ({doi})"

for phrase in (
    "A Lemma on Systems of Knotted Curves",
    "Birman",
    "Alexander 1923",
    "Alexander 1928",
    "Markov",
    "Fox",
    "Kauffman",
    "Moser",
    "Lacunas identificadas",
):
    assert phrase.lower() in (BIB + DIARY).lower(), f"Missing audit topic: {phrase}"

assert "não é o mesmo objeto" in DIARY
assert "testes de regressão" in DIARY
print(f"Stage 556 documentary audit: {len(REQUIRED)} persistent identifiers PASS")
print("Alexander braid theorem vs polynomial distinction PASS")
print("Primary-source scope and computational limitations PASS")
