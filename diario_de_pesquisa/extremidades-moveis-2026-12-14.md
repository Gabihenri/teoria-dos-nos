# Extremidades móveis: espaço de configurações e normalização — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** proposição de normalização demonstrada sob hipóteses de isotopia própria e extremidades rotuladas sem colisões.

## Questão

A equivalência dos fundamentos anteriores fixa toda a fronteira ponto a ponto. Para permitir extremidades móveis, introduzimos a configuração rotulada
\[
q(t)\in F_k(S^2)=\{(x_1,\ldots,x_k):x_i\ne x_j\}.
\]

## Resultado

Uma trajetória suave de configurações de pontos na esfera estende-se a uma isotopia \(g_t\) da esfera, iniciada na identidade. Pelo colar da fronteira, essa isotopia estende-se a uma isotopia ambiente \(G_t\) da bola. Para uma família de tangles \(T_t\) cujas extremidades seguem \(q(t)\), a família normalizada
\[
\widehat T_t=G_t^{-1}(T_t)
\]
tem extremidades fixas em \(q(0)\). Como difeomorfismos preservam embeddings, disjunção e propriedade própria, isso fornece uma isotopia relativa à fronteira fixa.

Se a configuração retorna ao ponto inicial, o laço representa elemento do grupo de tranças esféricas puras; para pontas não rotuladas, usa-se a configuração não ordenada. Esses laços podem agir sobre classes relativas, mas não se afirma fidelidade ou não trivialidade universal.

## Verificação de caso-limite

Para exatamente dois pontos rotulados, a projeção \(F_2(S^2)\to S^2\) no primeiro ponto é um fibrado com fibra \(S^2\setminus\{p\}\cong\mathbb R^2\), contrátil. A sequência de homotopia dá \(\pi_1(F_2(S^2))\cong\pi_1(S^2)=0\). Não se deve inferir daí uma decomposição global em produto. Portanto, não há laços não triviais de configurações ordenadas nesse caso.

## Literatura consultada

- Ray et al., *Topological Manifolds*, seção 19.3, Teorema 19.9: isotopy extension para isotopias próprias localmente planas e versão relativa à fronteira.
- Palmer–Tillmann (2022), *Point-pushing actions for manifolds with boundary*: espaços de configurações, grupos de tranças e ações de monodromia. É referência de contexto, não uma fonte que prove diretamente a extensão para pontos na fronteira da bola.

## Pendências

1. Determinar estabilizadores da ação de tranças esféricas sobre classes de tangles.
2. Construir exemplo explícito com \(k\ge3\) em que a ação seja não trivial.
3. Tratar pontas não rotuladas e permutações.
4. Investigar o que muda quando há colisão ou passagem pela fronteira.
