Auditoria Capítulo 6 — 2027-01-02

Fonte localizada: docs/pesquisa/06-poder-de-distincao-e-limites-dos-invariantes.md.

Cotejo: (1) Hopf/unlink: linking number 1 versus 0, complement groups Z² versus F₂, Jones expressions under Chapter 5 convention. (2) Borromean/unlink: pairwise linking numbers zero; |mu_123|=1 versus 0; multivariable Alexander and Jones retained with convention caveats. (3) P(-3,5,7)/unknot: Alexander equals 1 for both; Jones is nontrivial for the pretzel by Landvoy Proposition 5.1. Repository verifier checks the Laurent specialization, not a full independent state-sum calculation.

References in source: Alexander 1928, Fox 1953, Jones 1985, Milnor 1954, Landvoy 1998. references.bib does not currently contain these entries; the conversion gives explicit references rather than inventing BibTeX keys. Internal traceability points to stages 455, 497, 502–504 and 555.

Pending: inspect original stage artifacts; confirm orientation/basing for mu_123, braid closure identification, Jones normalization, and multivariable Alexander conventions; independent bibliography/language review; compile and visually inspect PDF.

Status: source located; conversion structure provisionally approved; mathematical and bibliographic review pending; visual audit pending; not editorially released. AH.854 remains unhomologated; C15 and Wh(C15) remain open; PDF/UA and full Volume I review remain pending.


## Reauditoria técnica da conversão — 2027-01-02

Na primeira gravação, a conversão continha barras invertidas duplicadas, incompatíveis com comandos LaTeX. A inspeção direta do arquivo detectou o problema antes de qualquer alegação de compilação. O arquivo foi corrigido para comandos LaTeX normais; as cinco referências fundamentais foram acrescentadas ao `references.bib`, e as citações foram ligadas por chaves BibTeX. A tabela comparativa passou a usar `tabularx` com três colunas elásticas para ocupar a largura do texto.

A verificação remota confirmou: `main.tex` inclui `ch06-invariant-limits`; as cinco chaves BibTeX existem; o arquivo agora contém comandos LaTeX com barras simples. Não há execução de CI associada aos commits consultados. Portanto, compilação, inspeção do PDF e auditoria visual permanecem pendentes. A inclusão técnica não representa aprovação matemática integral ou liberação editorial.


### Cotejo bibliográfico adicional

A leitura direta da fonte `fundamentals/alexander-jones-pretzel-comparison.md` confirmou que Landvoy prova a não trivialidade do Jones para `P(-3,5,7)` na Proposição 5.1; a expressão de Laurent reproduzida pelo repositório é a diferença algébrica da prova, não o Jones completo. A redação do capítulo preserva essa distinção. A conferência também detectou erro no prenome do autor em `references.bib` (Robert → Ryan), corrigido no commit `3e91f5a228e256948d8c26990bd5699653f0de24`.

A fonte primária do capítulo confirma as convenções declaradas para Hopf, Borromeu e Milnor, e explicita que a identificação da trança Borromeana e o cálculo do Jones são resultados auditados em etapas distintas. A auditoria editorial permanece parcial até cotejar diretamente os artefatos das Etapas 455, 497, 502–504 e 555.
