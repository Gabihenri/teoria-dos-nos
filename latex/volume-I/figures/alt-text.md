# Alt-text registry — Volume I

This registry is the editorial source of truth for figure/table descriptions. The LaTeX macro \alttext{...} emits the text to the CI log; the full bilingual record remains here. The presence of an SVG in the repository does not mean that it has passed independent mathematical review.

| ID | Source / object | Alt text (PT) | Alt text (EN) | State |
|---|---|---|---|---|
| ch04-fig-01-crossing | TikZ source in ch04-reidemeister-moves.tex | Um cruzamento transversal. O ramo horizontal A é contínuo e passa sobre o ramo vertical B, interrompido por uma pequena lacuna no cruzamento. | A single transverse crossing. The horizontal branch A is continuous and passes over the vertical branch B, which is interrupted by a small gap at the crossing. | Included in proof PDF; explanatory schematic |
| ch04-tab-01-moves | Table 4.1 in ch04-reidemeister-moves.tex | Tabela de três linhas: tipo I altera o número de cruzamentos em ±1; tipo II em ±2; tipo III não o altera. Os eventos genéricos são singularidade de ramo projetado, tangência de dois ramos e ponto triplo transversal. | Three-row table: type I changes crossing count by ±1; type II by ±2; type III leaves it unchanged. Generic events are a singular projected branch, tangency of two branches, and a transverse triple point. | Included in proof PDF |
| reidemeister-I | diagramas/reidemeister-I.svg | Diagrama vetorial do movimento I; a variante e os dados de sobre/baixo devem ser conferidos no SVG antes de publicação. | Vector diagram of the type-I move; the variant and over/under data must be checked against the SVG before publication. | Not yet inserted; review pending |
| reidemeister-II | diagramas/reidemeister-II.svg | Diagrama vetorial do movimento II; dois cruzamentos e respectivos dados de sobre/baixo. Revisão matemática independente pendente. | Vector diagram of the type-II move; two crossings and their over/under data. Independent mathematical review pending. | Not yet inserted; review pending |
| reidemeister-III | diagramas/reidemeister-III.svg | Diagrama vetorial do movimento III com três ramos e ordem de altura indicada; correspondência completa com o modelo PL ainda em auditoria. | Vector diagram of the type-III move with three branches and indicated height order; full correspondence with the PL model remains under audit. | Not yet inserted; review pending |

## Accessibility note

The current PDF proof is generated with pdfLaTeX and is not yet a fully tagged PDF/UA document. Alt text is recorded in the source manifest and build log, but semantic PDF tagging and publisher accessibility checks remain pending.
