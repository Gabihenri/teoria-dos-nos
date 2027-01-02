# Varredura preventiva de tabelas, referências e citações — 02/01/2027

## Escopo
Revisão dos seis arquivos LaTeX 38–43 no estado atual do branch main, incluindo todos os ambientes `tabular` encontrados, rótulos locais e cruzamentos pendentes já listados pelo log do build.

## Tabelas 38–43
- Cap.38: nenhum ambiente `tabular` encontrado.
- Cap.39: nenhum ambiente `tabular` encontrado.
- Cap.40: uma tabela; cabeçalho e todas as seis linhas de dados terminam com `\\`. Não há terminador ausente. A tabela usa `lll`; não há evidência de erro sintático. A largura efetiva depende da composição do PDF.
- Cap.41: uma tabela; cabeçalho e cinco linhas de dados terminam com `\\`. Não há terminador ausente. As larguras de colunas somam 90% de `\textwidth`, além de separações e tabcolsep; overfull de 1.30823 pt no log anterior deve ser conferido no PDF.
- Cap.42: uma tabela; cabeçalho e sete linhas de dados terminam com `\\`. Não há terminador ausente. A versão revista foi visualmente mais legível no PDF anterior.
- Cap.43: uma tabela; cabeçalho e seis linhas de dados terminam com `\\` no estado atual. A inspeção encontrou e corrigiu o problema de terminadores em lote; o build anterior ainda refletia uma revisão com erro. A versão atual precisa de compilação e inspeção visual.

Não foi feita mudança estrutural às tabelas 40–42 porque a revisão textual não identificou terminadores faltantes. A aprovação visual depende do PDF atual.

## Referências cruzadas
O log do build `53258468672` reportou 39 referências cruzadas não resolvidas. As seis fontes 38–43 têm apenas rótulos de capítulo locais e não contêm comandos `\ref`, `\eqref`, `\autoref`, `\cref` ou `\Cref` que possam ser corrigidos localmente. Os rótulos ausentes citados no log incluem:
- figuras: `fig:chapter-map`, `fig:generic-crossing`;
- lemas/tabela: `lem:type-I`, `lem:type-II`, `lem:type-III`, `tab:move-comparison`;
- seção: `sec:ch05-conventions`;
- capítulos: `ch:trefoil-ribbon-seifert`, `ch:trefoil-braid-closure`, `ch:fox-calculus-trefoil`, `ch:trefoil-group-structure`, `ch:dehn-surgery-trefoil`, `ch:trefoil-peripheral-structure`, `ch:exceptional-trefoil-fillings`, `ch:lens-space-classification`, `ch:simple-homotopy-whitehead`, `ch:whitehead-group-c7`, `ch:real-cyclotomic-subfield-c7`, `ch:index-cyclotomic-units-c7`, `ch:milnor-square-c7`, `ch:bass-determinant-c7`.
Não foram criados rótulos artificiais. Atribuir labels por semelhança nominal sem confirmar existência e conteúdo do alvo seria inseguro. As 39 ocorrências continuam pendentes até uma auditoria global dos capítulos 1–37 e reconciliação do mapa de capítulos.

## Citações e BibTeX
O arquivo `references.bib` contém 21 entradas distintas. As chaves verificadas incluem Reidemeister1932, Kawauchi1996, Queffelec2025, Landvoy1998, Alexander1928, Fox1953, Jones1985, Milnor1954, Moser1971, HanselmanRasmussenWatson2022, Birman1974, Rolfsen1976, Adams2004, Lickorish1997, Washington1997, Cohen1993, Neukirch1999, Bass1966, Milnor1971, Quillen1973 e DavisKirk2001.

A existência das 21 entradas foi confirmada por inspeção de `references.bib`. O build `53258468672` terminou em erro fatal no Cap.43 antes de completar a sequência de compilação e a verificação final. Portanto, as 42 ocorrências reportadas como citações não resolvidas não podem ser declaradas resolvidas apenas porque as chaves existem. Não foram acrescentadas fontes ou metadados por inferência. A próxima compilação deve confirmar o processamento BibTeX e eliminar os avisos `natbib`; depois, cada entrada ainda precisa de auditoria bibliográfica de edição, paginação e identificadores.

## Estado do build e inspeção visual
Build `53258670498` (commit `27ce01f`) estava `in_progress` na consulta; a nova revisão foi enviada enquanto esse build ainda corria, portanto ele não inclui necessariamente todas as alterações atuais. Novo build `53258676226` (commit `1762795`) também estava `in_progress` na última consulta.

O PDF anterior de 213 páginas (commit `a86e434`) confirmou capítulos 38–43 e foi objeto de inspeção visual dedicada. Não há ainda PDF validado para a versão atual, após as correções das tabelas/proveniências. A inspeção de 38–43 deve ser repetida assim que houver artefato do commit atual.

## Ressalvas científicas
A torção da colagem geométrica original C15 permanece em aberto. AH.854 não está homologada como auditoria completa. AH.886 permanece homologada somente no escopo restrito documentado. Nenhuma conclusão de equivalência topológica foi inferida dos cálculos auxiliares.
