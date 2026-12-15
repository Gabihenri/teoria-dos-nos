# Etapa 283 — Transporte dos ciclos periféricos para palavras em \(\pi_1\) — 15/12/2026

## Objetivo

Expressar os ciclos geométricos \(\mu_s\) e \(\lambda_s\) do toro da cúspide strand como palavras baseadas no grupo fundamental semissimplicial.

## Procedimento

O script `scripts/borromean_peripheral_pi1_words.py` reutiliza o mapa de subdivisão baricêntrica já auditado. Cada aresta antiga do toro é substituída pelo caminho de duas arestas de flags vértice–aresta. Os ciclos são transportados ao ponto-base da cúspide e avaliados na árvore geradora determinística.

A Etapa 282 foi alinhada ao mesmo ponto-base e à mesma ordenação de arestas não arbóreas. Assim, as palavras abaixo pertencem à mesma base \(g_1,\ldots,g_{673}\) da apresentação semissimplicial.

## Resultado exato

Com a convenção de orientação registrada no script:

\[
\mu_s = g_{628}^{-1}g_{583},
\]

\[
\lambda_s =
g_{502}^{-1}g_{501}g_{499}^{-1}g_{494}g_{496}^{-1}g_{568}.
\]

O caminho de \(\mu_s\) usa quatro arestas subdivididas e reduz livremente a comprimento 2. O caminho de \(\lambda_s\) usa oito arestas subdivididas e reduz livremente a comprimento 6. Ambos são fechados no ponto-base escolhido.

Os valores originais no toro continuam sendo
\[
\mu_s=e_{20}-e_{05},\qquad
\lambda_s=e_{03}+e_{14}-e_{12}-e_{06},
\]
com fronteira nula e matriz de períodos identidade para os cociclos periféricos já auditados.

## O que isso resolve e o que não resolve

**Resolvido:** os dois ciclos periféricos estão agora escritos como palavras explícitas na mesma base de geradores do 1-esqueleto semissimplicial.

**Ainda aberto:** a identificação de qualquer uma dessas palavras com um dos meridianos diagramáticos \(m_i\), e a construção do caminho ambiente marcado até o ponto-base/arcos do diagrama de Meilhan. Portanto, não se atribui índice a \(\mu_s\).

Certificado: `certificados/borromean_peripheral_pi1_words.json`. Script: `scripts/borromean_peripheral_pi1_words.py`.
