# Alt-text registry — Volume I

This registry is the editorial source of truth for visual objects. TikZ drawings are vector graphics in the compiled PDF; bilingual descriptions are kept here. The macro \alttext emits a description to the CI log. This does not by itself create PDF/UA structure or semantic alternative-text tags.

| ID | Chapter | Object / source code | Alt text (PT) | Alt text (EN) | Export / references | Audit state |
|---|---:|---|---|---|---|---|
| ch04-fig-02-crossing | 4 | \label{fig:generic-crossing}; TikZ in chapters/ch04-reidemeister-moves.tex | Cruzamento transversal curvo. O ramo azul horizontal A é contínuo, tem seta apontando para a direita e passa sobre o ramo verde-azulado B. Um halo branco interrompe visualmente B no cruzamento. | Curved transverse crossing. The blue horizontal branch A is continuous, has an arrow pointing right, and passes over the teal branch B. A white halo interrupts B at the crossing. | PDF vector output; fig:generic-crossing | **Corrigir** — visual redesign compiled pending; verify curve geometry, gap and labels in PDF |
| ch04-fig-01-chapter-map | 4 | \label{fig:chapter-map}; TikZ nodes/arrows in chapters/ch04-reidemeister-moves.tex | Quatro caixas conectadas em sequência: dados do diagrama, movimentos locais I–III, realização em bolas espaciais e dependência do teorema global em posição geral. | Four connected boxes in sequence: diagram data, local moves I–III, realization in spatial balls, and the global theorem's general-position dependency. | PDF vector output; fig:chapter-map | **Corrigir** — verify legibility, spacing and arrow routing in PDF |
| ch04-tab-01-moves | 4 | \label{tab:move-comparison}; tabularx in chapters/ch04-reidemeister-moves.tex | Tabela de três linhas: tipo I altera o número de cruzamentos em ±1; tipo II em ±2; tipo III não o altera. Os eventos genéricos correspondentes são singularidade de ramo projetado, tangência de dois ramos e ponto triplo transversal. | Three-row table: type I changes crossing count by ±1; type II by ±2; type III leaves it unchanged. The corresponding generic events are a singular projected branch, tangency of two branches, and a transverse triple point. | PDF vector/text output; tab:move-comparison | **Corrigir** — verify row contrast, column widths and bilingual caption in PDF |
| ch04-box-01-regular-diagram | 4 | conceptbox in chapters/ch04-reidemeister-moves.tex | Caixa conceitual que define diagrama regular e distingue o traço projetado dos dados de sobreposição. | Concept callout defining a regular diagram and distinguishing the projected trace from over/under data. | Live LaTeX text and tcolorbox vector frame | **Corrigir** — verify wrapping and contrast in PDF |
| ch04-box-02-type-I | 4 | lemma lem:type-I; style in preamble.tex | Caixa de lema: movimento I preserva o tipo de enlace quando realizado numa bola espacial com extremos fixos. | Lemma callout: type-I move preserves link type when realized in a spatial ball with fixed endpoints. | Live LaTeX text and tcolorbox vector frame | **Corrigir** — verify frame, heading and proof separation |
| ch04-box-03-type-II | 4 | lemma lem:type-II; style in preamble.tex | Caixa de lema: movimento II admissível preserva o tipo de enlace. | Lemma callout: an admissible type-II move preserves link type. | Live LaTeX text and tcolorbox vector frame | **Corrigir** — verify frame, heading and proof separation |
| ch04-box-04-type-III | 4 | lemma lem:type-III; style in preamble.tex | Caixa de lema: movimento III admissível preserva o tipo de enlace. | Lemma callout: an admissible type-III move preserves link type. | Live LaTeX text and tcolorbox vector frame | **Corrigir** — verify frame, heading and proof separation |
| ch04-box-05-sequence | 4 | proposition prop:sequence-preserves-link; style in preamble.tex | Caixa de proposição: uma sequência finita de isotopias planares e movimentos admissíveis I–III preserva o tipo de enlace. | Proposition callout: a finite sequence of planar isotopies and admissible moves I–III preserves link type. | Live LaTeX text and tcolorbox vector frame | **Corrigir** — verify frame, heading and proof separation |

## Visual style standard — Volume I

- Scientific-book palette: restrained navy for primary strands and frames, muted teal for secondary strands, white crossing halos; color is redundant with line continuity and explicit labels.
- Curves use smooth Bézier paths, rounded caps and joins; arrows indicate orientation only when orientation is part of the stated convention.
- Crossings must show an unambiguous over/under relation through a clean white halo on the underpassing strand. No shadow may obscure topology.
- Diagram labels must remain readable at the printed 6.5 × 9.5 in trim size. Shadows are subtle and decorative only.
- TikZ is the editable source and the PDF output is vector. Raster screenshots are not accepted as master figures.
- Theorem and proposition callouts use pale fills and thin frames; they must not compete with body text. Concept boxes use a distinct but restrained teal frame.
- Tables use booktabs rules, adequate row height, controlled column widths, and restrained alternating shading. No vertical rules.
- All figures and tables require bilingual captions, stable labels, references in prose where relevant, and bilingual alt-text records.
- 3D renderings are included only when they clarify a spatial claim and have a mathematically specified embedding; no decorative 3D knot is allowed to imply an unproved equivalence.

## Accessibility note

The current pdfLaTeX output remains untagged (Tagged: no). Bilingual alt text in this registry and log output are editorial metadata, not semantic PDF/UA tagging. PDF/UA implementation remains a separate release gate.
