# Etapa 284 — Separação das cúspides e identificação da cúspide knot strand — 15/12/2026

## Objetivo

Separar as três classes de vértices ideais da triangulação de oito tetraedros e certificar em qual delas estão os ciclos periféricos transportados na Etapa 283.

## Resultado combinatório

A relação de equivalência induzida pelos 16 emparelhamentos de faces produz três classes de cúspides, com 4, 24 e 4 triângulos truncados. A classe intermediária, identificada como cúspide 2 na ordenação determinística do script, tem link celular com 12 vértices, 36 arestas e 24 faces, característica de Euler zero, conectividade verificada e nenhuma face degenerada na representação usada.

As duas outras classes têm 4 triângulos cada e links celulares com 2 vértices, 6 arestas e 4 faces. A auditoria registra quatro fronteiras de 2-células degeneradas em cada uma; elas não devem ser tratadas como complexos simpliciais sem ressalvas.

Os ciclos \(\mu_s\) e \(\lambda_s\) pertencem à mesma classe, a cúspide 2. Uma segunda checagem compara essa classe com a saída de `scripts/borromean_mark_cusp_components.py` e confirma que ela é exatamente
\[
\{(t,v):0\leq t\leq7,\ v\in\{1,2,3\}\}.
\]

## Identificação geométrica

Ibarra, Mathews e Purcell descrevem a triangulação de oito tetraedros do exterior dos Borromeanos e distinguem as duas cúspides dos crossing circles da cúspide da knot strand. A Figura 2.3(B) é explicitamente a vizinhança triangulada da cúspide knot strand e marca as curvas \(\mu\) e \(\lambda\). A classe de 24 triângulos coincide com essa cúspide.

Referência primária: D. Ibarra, D. V. Mathews e J. S. Purcell, *On Geometric Triangulations of Double Twist Knots*, §2.1, Tabela 2.2 e Figuras 2.1 e 2.3: https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

## Conclusão e limite

**Estabelecido:** \(\mu_s,\lambda_s\) são os ciclos periféricos da cúspide geométrica knot strand na triangulação de Ibarra–Mathews–Purcell.

**Não estabelecido:** qual dos rótulos \(m_1,m_2,m_3\) de Meilhan corresponde a essa componente. O artigo da triangulação e o diagrama de Meilhan não fornecem, nas passagens examinadas, uma isotopia marcada entre as ordenações das componentes. A numeração 2 da classe computacional é apenas um identificador interno; não é o índice de Wirtinger.

Certificado: `certificados/borromean_ideal_cusp_classes.json`. Script: `scripts/borromean_ideal_cusp_classes.py`.
