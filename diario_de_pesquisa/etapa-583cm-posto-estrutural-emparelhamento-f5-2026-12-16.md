# Etapa 583-CM — posto estrutural por emparelhamento bipartido

**Data:** 16/12/2026  
**Estado:** homologada pela CI 49714386319; certificado conferido.

## 1. Pergunta

As etapas anteriores mediram posto algébrico exato 695.304 sobre F5 e identificaram 4.350 colunas isoladas. O padrão de zeros e não zeros pode, por si só, impor um limite mais forte ao posto? Para responder, calcularemos o posto estrutural da matriz como a cardinalidade de um emparelhamento máximo no grafo bipartido entre linhas e colunas.

## 2. Método

- Cada linha da matriz esparsa é um vértice à esquerda.
- Cada coluna é um vértice à direita.
- Uma aresta representa um coeficiente não nulo no sistema exportado.
- O emparelhamento máximo é calculado com `scipy.sparse.csgraph.maximum_bipartite_matching`.
- O arquivo de entrada é validado pelo SHA-256 do manifesto.
- O resultado é comparado ao posto algébrico já homologado sobre F5: 695.304.

O grafo possui 1.629.156 vértices de linha, 791.676 vértices de coluna e 2.984.225 arestas.

## 3. Interpretação prevista

O posto estrutural é um limite superior para o posto numérico sobre qualquer corpo. A diferença entre o posto estrutural e o posto algébrico sobre F5 quantifica dependências que não são impostas apenas pelo padrão de incidência.

## 4. Limites

O emparelhamento máximo não constrói uma base do núcleo e não explica a origem algébrica das dependências. O cálculo não estabelece subespaços geométricos invariantes nem conjugação não linear.

## 5. Resultado homologado

A CI `49714386319` foi aprovada; o artefato `16961581039` foi baixado e conferido. O emparelhamento máximo produziu:
- posto estrutural: **751.818**;
- colunas não emparelhadas: **39.858**;
- posto algébrico exato já homologado sobre F5: **695.304**;
- nulidade algébrica sobre F5: **96.372**;
- diferença entre posto estrutural e posto algébrico: **56.514**.

## 6. Conclusão matemática delimitada

O padrão de incidência permite um posto de até 751.818, mas a matriz concreta sobre F5 alcança apenas 695.304. Portanto, **56.514 perdas adicionais de posto não são impostas apenas pelo padrão de zeros e não zeros**. São dependências algébricas que dependem dos valores dos coeficientes e/ou das características do corpo.

A nulidade estrutural mínima é 39.858; a nulidade algébrica observada em F5 é 96.372, excedendo esse limite por 56.514. Isso fornece uma separação quantitativa entre restrições combinatórias do grafo de incidência e dependências algébricas da matriz.

O certificado está em `certificados/borromean_stage583cm_posto_estrutural_matching_f5.json`. A análise ainda não identifica a origem dessas dependências, nem estabelece uma base canônica ou conjugação não linear.
