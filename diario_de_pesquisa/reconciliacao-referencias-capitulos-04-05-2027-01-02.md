# Reconciliação inicial de referências cruzadas — capítulos 4 e 5 — 02/01/2027

## Resultado por alvo

| Alvo | Objeto real localizado | Arquivo | Ação |
|---|---|---|---|
| `fig:chapter-map` | Figura TikZ “Mapa do capítulo”, com quatro nós conectados e legenda bilíngue | `latex/volume-I/chapters/ch04-reidemeister-moves.tex` | Confirmado que a figura existente já contém `\label{fig:chapter-map}`; nenhuma alteração necessária. |
| `fig:generic-crossing` | Figura TikZ de cruzamento com ramo superior azul, ramo inferior teal e lacuna branca | `latex/volume-I/chapters/ch04-reidemeister-moves.tex` | Confirmado rótulo já presente após `\alttext`; nenhuma alteração necessária. |
| `lem:type-I` | Lema “Local preservation under Move I” com demonstração | `latex/volume-I/chapters/ch04-reidemeister-moves.tex` | Rótulo existente no ambiente lemma; nenhuma alteração necessária. |
| `lem:type-II` | Lema “Local preservation under Move II” com demonstração | `latex/volume-I/chapters/ch04-reidemeister-moves.tex` | Rótulo existente no ambiente lemma; nenhuma alteração necessária. |
| `lem:type-III` | Lema “Local preservation under Move III” com demonstração | `latex/volume-I/chapters/ch04-reidemeister-moves.tex` | Rótulo existente no ambiente lemma; nenhuma alteração necessária. |
| `tab:move-comparison` | Tabela comparativa I/II/III em tabularx, com caption e alttext | `latex/volume-I/chapters/ch04-reidemeister-moves.tex` | Rótulo existente no ambiente table; nenhuma alteração necessária. |
| `sec:ch05-conventions` | Seção “Objectives and conventions” | `latex/volume-I/chapters/ch05-unknot-hopf-link.tex` | Rótulo existente na declaração da seção; nenhuma alteração necessária. |

## Conclusão
Os sete alvos nomeados existem e estão rotulados corretamente nas fontes atuais do branch main. A auditoria não encontrou lacuna editorial nesses sete casos. Nenhum rótulo foi adicionado ou alterado, pois isso seria redundante e poderia criar duplicidade. Os comandos `\cref` e `\ref` existentes apontam para rótulos reais.

O arquivo `ch05-table-unknot-hopf-unlink.tex` contém duas tabelas auxiliares, com rótulos `tab:unknot-hopf-unlink-structure` e `tab:unknot-hopf-unlink-polynomials`; não são o alvo `tab:move-comparison`, que está no Capítulo 4.

## Builds
Build `53258676226` (commit `1762795`) e Pages `53258874792` foram consultados separadamente; o estado de cada execução deve ser lido pela resposta do GitHub Actions. Não atribuir a um artefato o conteúdo de commit posterior.

## Escopo restante
A reconciliação dos demais alvos (capítulos 7–37, figuras e rótulos de capítulos) continua. Para cada um, será exigida inspeção do objeto e do destino antes de qualquer modificação. Não criar figuras, lemas ou tabelas para satisfazer referências sem previsão no inventário visual/plano.

## Ressalvas
A torção da colagem geométrica original C15 permanece em aberto. AH.854 não está homologada como auditoria completa. AH.886 permanece restrita ao escopo homologado. A inspeção visual dos capítulos 38–43 depende do PDF mais recente e não é inferida da simples presença dos rótulos.


## PDF do build 53258676226 e inspeção visual 38–43

Build `53258676226` concluiu com sucesso no commit `1762795b16fec9f973e252ea6fae5fe38746e8b1`. Artefato `18449409753` baixado e inspecionado. PDF com 213 páginas. O texto extraído confirma os capítulos 38–43 nas páginas físicas:
- Cap.38: p.185;
- Cap.39: pp.189–192;
- Cap.40: pp.193–196;
- Cap.41: pp.197–200;
- Cap.42: pp.201–206;
- Cap.43: pp.207–210.

A inspeção visual das páginas renderizadas confirma hierarquia editorial consistente, texto legível e ausência de conteúdo evidentemente cortado nas amostras. Cap.42: tabela epistemológica legível, sem extrapolação aparente. Cap.43: tabela final ainda densa, mas cabe na página; recomenda-se legibilidade em ampliação antes da aprovação final. Cap.39 e 41: proveniências agora aparecem dentro da largura útil na versão do artefato. Cap.40: proveniência e parágrafos precisam de atenção: o log ainda registra overfull grande (116.88661 pt) em parágrafo do Cap.40, apesar de a amostra visual não mostrar corte evidente em miniatura; deve-se abrir a página em resolução integral e corrigir antes de aprovação tipográfica. Também há overfulls severos nos capítulos iniciais (298.28 pt, 195.49 pt, 111.42 pt, 201.29 pt, 186.49 pt e 179.80 pt), além de 0.31857 pt residual e 1.30823 pt no Cap.41. A inspeção integral dessas linhas está pendente.

PDF metadata: `Tagged: no`; PDF/UA continua não certificado.

## Página pública
A execução Pages `53258874792` terminou com sucesso no commit `b85a7c0`. A tentativa de abrir diretamente `https://gabihenri.github.io/teoria-dos-nos/` pela ferramenta de navegação falhou com erro de acesso interno. Portanto, Pages success foi confirmado, mas o conteúdo servido não pôde ser inspecionado diretamente nesta sessão.

## Situação das sete referências desta reconciliação
Os sete alvos estão resolvidos por confirmação do rótulo existente no objeto real; nenhuma alteração no conteúdo LaTeX era necessária. O registro foi criado sem adicionar rótulos duplicados. A reconciliação dos demais alvos continua.
