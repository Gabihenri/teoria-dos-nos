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
