# Etapa 247 — Auditoria visual das ocorrências Δᵢʲ na cúspide da strand — 15/12/2026

## 1. Fonte e leitura em resolução de página

Foi reaberto o PDF primário de Ibarra, Mathews e Purcell e inspecionada diretamente a página 5, Figura 2.3(b), em imagem de página completa. A extração textual isolada da figura não preserva adequadamente a disposição espacial dos rótulos; por isso, a leitura desta etapa distingue explicitamente o que é visível no desenho do que é dado pela Tabela 2.2.

Fonte: Ibarra, Mathews e Purcell, “On Geometric Triangulations of Double Twist Knots”, Figura 2.3 e Tabela 2.2, pp. 4–5.
PDF: https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

## 2. O que a figura fixa

A Figura 2.3(b) apresenta a vizinhança da cúspide da strand como uma faixa retangular triangulada. Nela:
- os triângulos são rotulados por símbolos Δᵢʲ;
- as posições dos rótulos são parte dos dados visuais e não podem ser descartadas;
- os vértices geométricos indicados incluem r, r′, x, y e p;
- μ é indicado na direção vertical e λ na direção horizontal.

A Tabela 2.2 associa cada rótulo Δᵢʲ a um tetraedro t, conforme a bijeção já registrada na Etapa 245. Cada tetraedro tem três vértices locais na cúspide da strand, logo contribui com três triângulos de link. A leitura visual é compatível com essa multiplicidade: três ocorrências triangulares por tetraedro, totalizando 24.

## 3. Limite da identificação

A figura não imprime os índices locais Regina v=1,2,3 nos cantos ou nas três ocorrências triangulares. Assim, a informação “este triângulo pertence ao tetraedro t” não basta para determinar qual ocorrência é (t,1), (t,2) ou (t,3).

Também não basta reconhecer visualmente os nomes r,r′,x,y,p: é necessário transcrever quais vértices de cada triângulo se identificam após os pareamentos. A figura oferece uma representação geométrica; a Tabela 2.2 oferece mapas de faces. A correspondência entre os cantos desenhados e os vértices locais precisa ser derivada comparando esses dois conjuntos de dados.

## 4. Consequência para a enumeração

A enumeração da Etapa 247 deve usar como dados de entrada uma lista de 24 triângulos desenhados, cada um com:
1. rótulo Δᵢʲ;
2. posição na faixa (célula/região da figura);
3. três cantos geométricos;
4. três lados e suas identificações;
5. orientação induzida.

Só então será possível comparar com os 24 triângulos (t,v) reconstruídos pela Tabela 2.2. Não se deve substituir a transcrição por uma atribuição ad hoc baseada em graus dos vértices.

## 5. Resultado e classificação

- **Confirmado na fonte:** a Figura 2.3(b) fornece uma disposição espacial triangulada e rótulos Δᵢʲ; a Tabela 2.2 fornece os face pairings e a identificação de cada Δᵢʲ com t.
- **Compatível com a construção:** três ocorrências de triângulo por tetraedro, 24 no total.
- **Ainda não concluído:** transcrição exata dos 24 triângulos como triplas de vértices geométricos, identificação dos cantos com v=1,2,3, isomorfismo marcado, e edge-paths μ,λ.
- **Sem alegação de novidade:** esta etapa é uma auditoria de fonte e de requisitos para a enumeração.

A principal decisão metodológica é preservar a posição e a incidência dos triângulos da figura. Uma lista de rótulos sem a geometria dos cantos não é suficiente para resolver o problema.
