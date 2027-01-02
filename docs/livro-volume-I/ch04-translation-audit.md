# Chapter 4 English translation audit — pass 1

**Date:** 2027-01-01  
**Source:** docs/pesquisa/04-movimentos-reidemeister-modelos-locais.md  
**Target:** manuscrito/en/ch04-reidemeister-moves-draft.md  
**Status:** terminology and scope pass completed; mathematical and copy-editing review still open.

## 1. Terminology decisions

| Portuguese | English used | Decision |
|---|---|---|
| enlace | link | Standard English terminology in knot theory. |
| tipo de enlace | link type | Retained consistently. |
| isotopia ambiente | ambient isotopy | Retained; do not shorten to “isotopy” where ambiguity matters. |
| cruzamento | crossing | Retained for a double point of the projection. |
| ramo superior / ramo inferior | overpassing / underpassing branch | Preferred to “upper/lower branch,” which could suggest the vertical coordinate in the page. |
| isotopia planar | planar isotopy | Retained. |
| movimento tipo I/II/III | type-I/II/III move | Hyphenation standardized in running prose. |
| enlace tame | tame link | Retained; avoid silently replacing with “smooth link,” since tame and smooth are not identical categories without further hypotheses. |

## 2. Scope comparison

The English draft preserves the ten-part structure of the Portuguese source:
1. aim and scope;
2. local diagram data;
3–5. moves I, II, III and local preservation;
6. planar isotopy and local support;
7. preservation proposition and global converse boundary;
8. comparison table;
9. common misinterpretations;
10. epistemic status and dependencies.

No new theorem or stronger claim is introduced. The former “Figure plan” paragraph has been removed from the manuscript body and its production concerns remain in this audit. Dedicated working SVGs exist for all three moves, but none is approved for production.

## 3. Mathematical review flags — not resolved by translation

### 3.1 Local isotopy claims

The three local lemmas state that the spatial arcs can be isotoped relative to their endpoints while remaining embedded/disjoint. This is the correct geometric content of admissibility, but the present proofs are schematic: they do not provide explicit coordinate models or a cited local isotopy-extension result.

For a pedagogical chapter this may be acceptable as a proof sketch if the preceding chapter establishes the relevant local models. For a research-level exposition, either:
- supply explicit local parametrizations/isotopies for I, II, III; or
- cite a precise standard source and state exactly which local theorem is being invoked.

Do not upgrade these paragraphs to “complete proofs” without closing this point.

### 3.2 Move I

The phrase “two mirror-image variants” should be checked against the chosen orientation and crossing-sign conventions. The move has the two curl signs; the figure must display a genuine one-crossing curl with one branch explicitly overpassing. The current combined SVG does not meet that standard. A dedicated type-I SVG exists; its strand pairing and crossing data are still under review.

### 3.3 Move II

The two crossings in a standard type-II move have opposite crossing signs. The height data must show one spatial arc over the other at both crossings (or the globally reversed version). A figure in which the overpassing role changes between the two crossings is not the standard admissible type-II local model. This must be explicitly verified in the replacement figure.

### 3.4 Move III

The three branches have a consistent total height order. At the three projected crossings, the over/under relations must be those induced by that same order. The critical triple point occurs in the projection, not in the embedded link. The replacement figure must show all three crossings and their over/under data, not just one white gap.

### 3.5 Global theorem boundary

The chapter correctly separates local preservation from the converse direction of Reidemeister's theorem. Preserve this distinction in all future revisions. The global direction requires a genericity argument for a movie of projections and a finite classification of exceptional events; the local lemmas do not prove it.

## 4. Bibliography

The title typo “knotentheorie” has been corrected to “Knotentheorie” in the Portuguese source and English draft. The bibliographic record is still incomplete:
- verify the title page and imprint of the exact 1932 copy consulted;
- confirm series title/volume and publisher data from that copy;
- add page or theorem references for the local move statements;
- verify the exact edition and relevant pages for Adams and Kawauchi.

No page numbers have been invented.

## 5. Translation quality and editorial limitations

- Mathematical notation is retained in LaTeX.
- “Tame link” is preserved rather than silently normalized to “smooth link.”
- “Overpassing branch” is used to distinguish diagrammatic height data from page coordinates.
- The comparison table is a faithful summary, not a replacement for the local models.
- The draft is not yet copy-edited by a native academic editor.
- The figures are not approved and must not be inserted as final production art.

## 6. Release decision

**Not released as a sample.** The English draft has also undergone a formatting pass that converted accidental literal `\\n` sequences into paragraph breaks and moved the figure-production plan out of the manuscript body. The translation is a useful working draft, but the chapter still requires:
1. explicit/cited local isotopy arguments;
2. replacement Reidemeister figures with complete height data;
3. bibliographic verification;
4. independent mathematical review;
5. academic English copy-editing.

CI can check file presence and editorial labels only. It cannot certify these mathematical or linguistic requirements.


## 7. Reinspeção visual da amostra LaTeX — build 301 (02/01/2027)

A prova integral do build 301 (217 páginas) foi renderizada e inspecionada nas páginas físicas 32–38, correspondentes ao capítulo 4. O mapa do capítulo, o cruzamento genérico, a tabela de comparação, as caixas conceituais, os lemas e a proposição estão legíveis; legendas PT/EN e texto alternativo bilíngue permanecem consistentes. Não foram observados cortes ou colisões nesses objetos. A referência à antiga Figura 4.1 permanece corrigida para Figura 4.2.

**Estado:** APROVADO VISUALMENTE nesta prova para os objetos inspecionados. A revisão matemática independente dos modelos locais, a conferência bibliográfica e o copy-editing continuam pendentes. A prova permanece sem marcação PDF/UA (`Tagged: no`).
