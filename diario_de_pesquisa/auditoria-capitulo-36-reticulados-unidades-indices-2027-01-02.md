# Auditoria editorial preliminar — Capítulo 36

Data: 02/01/2027.

## Plano e fonte

A matriz `docs/livro-volume-I/chapter-map-pt.md` reserva o Capítulo 36 para “Reticulados integrais de unidades e índices”, com embeddings, reguladores, saturação e forma normal de Smith. A árvore não continha documento numerado 36 em `docs/pesquisa/`; os capítulos 26 e 29 e os registros técnicos C15 são antecedentes temáticos, não um documento-fonte integral para o novo capítulo.

## Conteúdo criado

- `docs/pesquisa/36-reticulados-integrais-unidades-indices.md`
- `latex/volume-I/chapters/ch36-integral-unit-lattices.tex`

O capítulo apresenta o mapa logarítmico, o teorema das unidades de Dirichlet, a relação entre covolume e índice, saturação e forma normal de Smith. Inclui o exemplo (C_7), distinguindo o índice 3 do subgrupo residual (E_0) no grupo de unidades reais e o índice 6 das unidades de Bass em (E_0).

## Rigor e limites

- O teorema das unidades de Dirichlet é citado como resultado externo, com referências a Neukirch e Cohen.
- A relação covolume/índice é demonstrada por contagem de domínios fundamentais.
- A forma normal de Smith é enunciada e recebe um esboço construtivo de demonstração por operações unimodulares e algoritmo euclidiano.
- O exemplo numérico é herdado dos capítulos 26 e 29; nenhum novo certificado computacional é alegado.
- Não se usa aproximação decimal de regulador como prova de índice.
- Não se transfere o exemplo (C_7) automaticamente a (C_{15}). As questões de (SK_1), identificação global de (Wh(C_{15})) e torção da colagem original continuam separadas.

## Estado

Fonte Markdown criada, fonte LaTeX criada e integrada no mestre; matriz editorial, índice público e navegação MkDocs atualizados. Build LaTeX, revisão matemática especializada e inspeção visual do Capítulo 36 ainda pendentes. Classificação: **TRABALHO EDITORIAL**.
