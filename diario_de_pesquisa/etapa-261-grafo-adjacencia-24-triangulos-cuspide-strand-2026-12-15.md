# Etapa 261 — Grafo de adjacência dos 24 triângulos da cúspide strand — 15/12/2026

## 1. Fonte e método

A Figura 2.3(B) e a Tabela 2.2 de Ibarra–Mathews–Purcell descrevem a triangulação da cúspide da strand. A tabela fornece os mapas de pareamento das quatro faces de cada um dos oito tetraedros; o artigo declara que esses dados estão na notação de Regina e que as três cúspides herdam a triangulação indicada na Figura 2.3. Fonte primária: https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf, pp. 4–5, Tabela 2.2 e Figura 2.3.

Nesta etapa, a adjacência é calculada a partir dos mapas de face da Tabela 2.2, não inferida pela proximidade visual dos triângulos no desenho. Para cada tetraedro (tin\{0,\ldots,7\}) e vértice local (v\in\{1,2,3\}) pertencente à cúspide strand, denotamos o triângulo do link por (T_{t,v}). Seu lado oposto ao canto (w\ne v) está contido na face do tetraedro oposta a (w).

## 2. Regra de adjacência

Se a face oposta a (w) do tetraedro (t) é pareada com a face do tetraedro (u) por uma bijeção de vértices (phi), então
[
T_{t,v}\sim T_{u,\phi(v)}
]
e o lado correspondente no triângulo vizinho é o lado oposto a (phi(w)).

Cada triângulo deve ter exatamente três lados pareados. A tabela abaixo registra os três vizinhos, incluindo os índices dos lados em cada ocorrência.

## 3. Tabela de adjacência

| Triângulo | Vizinhos (lado de origem → triângulo vizinho; lado correspondente) |
|---|---|
| 0 / 1 | lado 0 → 5 / 1 (lado 0); lado 2 → 1 / 1 (lado 3); lado 3 → 3 / 1 (lado 2) |
| 0 / 2 | lado 0 → 5 / 3 (lado 0); lado 1 → 1 / 1 (lado 2); lado 3 → 3 / 3 (lado 2) |
| 0 / 3 | lado 0 → 5 / 2 (lado 0); lado 1 → 1 / 3 (lado 2); lado 2 → 1 / 2 (lado 3) |
| 1 / 1 | lado 0 → 4 / 1 (lado 0); lado 2 → 0 / 2 (lado 1); lado 3 → 0 / 1 (lado 2) |
| 1 / 2 | lado 0 → 4 / 3 (lado 0); lado 1 → 2 / 2 (lado 3); lado 3 → 0 / 3 (lado 2) |
| 1 / 3 | lado 0 → 4 / 2 (lado 0); lado 1 → 2 / 1 (lado 3); lado 2 → 0 / 3 (lado 1) |
| 2 / 1 | lado 0 → 6 / 3 (lado 0); lado 2 → 3 / 2 (lado 1); lado 3 → 1 / 3 (lado 1) |
| 2 / 2 | lado 0 → 6 / 2 (lado 0); lado 1 → 3 / 2 (lado 3); lado 3 → 1 / 2 (lado 1) |
| 2 / 3 | lado 0 → 6 / 1 (lado 0); lado 1 → 3 / 1 (lado 3); lado 2 → 3 / 3 (lado 1) |
| 3 / 1 | lado 0 → 7 / 1 (lado 0); lado 2 → 0 / 1 (lado 3); lado 3 → 2 / 3 (lado 1) |
| 3 / 2 | lado 0 → 7 / 3 (lado 0); lado 1 → 2 / 1 (lado 2); lado 3 → 2 / 2 (lado 1) |
| 3 / 3 | lado 0 → 7 / 2 (lado 0); lado 1 → 2 / 3 (lado 2); lado 2 → 0 / 2 (lado 3) |
| 4 / 1 | lado 0 → 1 / 1 (lado 0); lado 2 → 5 / 1 (lado 3); lado 3 → 7 / 1 (lado 2) |
| 4 / 2 | lado 0 → 1 / 3 (lado 0); lado 1 → 5 / 1 (lado 2); lado 3 → 7 / 3 (lado 2) |
| 4 / 3 | lado 0 → 1 / 2 (lado 0); lado 1 → 5 / 3 (lado 2); lado 2 → 5 / 2 (lado 3) |
| 5 / 1 | lado 0 → 0 / 1 (lado 0); lado 2 → 4 / 2 (lado 1); lado 3 → 4 / 1 (lado 2) |
| 5 / 2 | lado 0 → 0 / 3 (lado 0); lado 1 → 6 / 2 (lado 3); lado 3 → 4 / 3 (lado 2) |
| 5 / 3 | lado 0 → 0 / 2 (lado 0); lado 1 → 6 / 1 (lado 3); lado 2 → 4 / 3 (lado 1) |
| 6 / 1 | lado 0 → 2 / 3 (lado 0); lado 2 → 7 / 2 (lado 1); lado 3 → 5 / 3 (lado 1) |
| 6 / 2 | lado 0 → 2 / 2 (lado 0); lado 1 → 7 / 2 (lado 3); lado 3 → 5 / 2 (lado 1) |
| 6 / 3 | lado 0 → 2 / 1 (lado 0); lado 1 → 7 / 1 (lado 3); lado 2 → 7 / 3 (lado 1) |
| 7 / 1 | lado 0 → 3 / 1 (lado 0); lado 2 → 4 / 1 (lado 3); lado 3 → 6 / 3 (lado 1) |
| 7 / 2 | lado 0 → 3 / 3 (lado 0); lado 1 → 6 / 1 (lado 2); lado 3 → 6 / 2 (lado 1) |
| 7 / 3 | lado 0 → 3 / 2 (lado 0); lado 1 → 6 / 3 (lado 2); lado 2 → 4 / 2 (lado 3) |

## 4. Auditorias combinatórias

A reconstrução produz:
- 24 ocorrências triangulares (T_{t,v});
- 72 incidências de lados (três por triângulo);
- 36 órbitas de lados pareados;
- cada triângulo tem grau 3 no multigrafo dual;
- todos os pareamentos são recíprocos.

A verificação de reciprocidade foi feita comparando, para cada lado (s) de (T_{t,v}), o lado correspondente (s') de seu vizinho, e confirmando que o pareamento de (s') retorna à ocorrência e ao lado originais. Resultado computacional da reconstrução: PASS; número de órbitas distintas de lados: 36.

A adjacência é um multigrafo com incidências etiquetadas: não se deve substituir a tabela por um conjunto simples de pares de triângulos, pois duas ocorrências triangulares podem compartilhar mais de um lado após as identificações.

## 5. Limite desta etapa

A tabela é uma reconstrução combinatória derivada da Tabela 2.2. Ela ainda não é o grafo **marcado geometricamente** da Figura 2.3(B): não atribuímos as posições da figura nem os rótulos gráficos (r,r',x,y,p) aos cantos (V_0,\ldots,V_{11}), e não identificamos quais lados desenhados representam cada uma das 36 órbitas.

A Figura 2.3(B) mostra a disposição plana e as direções (mu,lambda), mas uma transcrição geométrica completa ainda precisa registrar, para cada uma das 24 regiões, seus três cantos ordenados e os três lados com suas incidências. A adjacência algébrica desta etapa é a referência de comparação para essa transcrição.

## 6. Conclusão e próximo passo

**Resultado:** grafo dual de adjacência completamente especificado por 24 triângulos e 36 pareamentos de lados, derivado dos mapas de face publicados.

**Não concluído:** isomorfismo marcado com a disposição da Figura 2.3(B), identificação dos 12 vértices com as ocorrências gráficas e reconstrução dos edge-paths periféricos (mu) e (lambda).

Próximo passo: transcrever os 24 triângulos da Figura 2.3(B) em uma grade geométrica com vértices e lados individualizados e testar se sua adjacência coincide com a tabela acima, sem fundir ocorrências por igualdade de rótulo.

Não há alegação de novidade; esta é uma reconstrução combinatória da triangulação publicada.
