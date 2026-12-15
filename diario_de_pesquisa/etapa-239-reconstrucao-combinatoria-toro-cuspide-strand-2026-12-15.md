# Etapa 239 — Reconstrução combinatória do toro da cúspide da strand — 15/12/2026

## 1. Objetivo

Avançar da correspondência geométrica ainda ambígua da Etapa 238 para uma reconstrução independente do link da cúspide, usando exclusivamente os emparelhamentos de faces da Tabela 2.2 de Ibarra–Mathews–Purcell.

## 2. Fonte primária

A Tabela 2.2 lista os emparelhamentos das quatro faces de cada um dos oito tetraedros (página impressa 4). O texto afirma que as três cúspides herdam as triangulações da Figura 2.3. A Figura 2.3(b), página impressa 5, mostra a triangulação rotulada da cúspide da strand e as direções μ e λ.

Fonte: D. Ibarra, D. V. Mathews e J. S. Purcell, “On Geometric Triangulations of Double Twist Knots”, §2.1, Tabela 2.2 e Figura 2.3. PDF dos autores: https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf.

## 3. Construção combinatória

Cada triângulo do link da cúspide da strand é indexado por um par (t,v), em que t∈{0,…,7} identifica o tetraedro e v∈{1,2,3} é o vértice ideal local da classe C_s, conforme a Etapa 236.

Os três cantos do triângulo correspondem às três arestas locais (v,w), com w∈{0,1,2,3}\\{v}. Ao colar faces de tetraedros, essas arestas locais pertencem a classes globais de arestas ideais. A Tabela 2.2 determina essas identificações sem necessidade de escolher coordenadas ou rótulos gráficos.

A reconstrução computacional produz:
- 24 triângulos, indexados por (t,v);
- 8 classes globais de arestas ideais, que são os vértices do link da cúspide;
- 72 incidências orientadas de lados de triângulos, emparelhadas reciprocamente em 36 arestas do link.

Para cada lado do triângulo (t,v), o lado oposto ao canto w está contido na face do tetraedro que omite w. O mapa de face da Tabela 2.2 transporta (t,v,w) para a ocorrência correspondente no tetraedro adjacente. A reciprocidade dos 72 lados foi verificada por composição com o mapa inverso.

## 4. Resultado e limite

A triangulação combinatória do link da strand pode agora ser reconstruída integralmente a partir da tabela, sem depender da leitura visual dos pequenos triângulos da Figura 2.3(b). O script imprime, para cada (t,v), as três classes de arestas que representam os cantos do triângulo.

Isso ainda não identifica as classes de arestas com os rótulos geométricos r,r′,p,x,y na figura. Também não extraiu os caminhos μ e λ. Para isso, ainda é necessário comparar o complexo de link reconstruído com a triangulação desenhada, determinando uma isomorfia marcada (ou enumerando as isomorfias possíveis) e respeitando as orientações.

Não foram calculados nesta etapa H_1 do toro, o determinante de interseção de μ e λ, nem produtos cup ou Massey.

## 5. Verificação computacional

O novo script scripts/borromean_strand_cusp_link.py:
- transcreve os 32 mapas de face da Tabela 2.2;
- calcula as classes globais das 48 ocorrências locais de arestas do conjunto de tetraedros;
- constrói os 24 triângulos da cúspide da strand;
- verifica os 72 lados orientados e sua reciprocidade.

Saída da execução independente:
- “Strand-cusp link triangles: 24 — PASS”;
- “Ideal edge classes: 8 — PASS”;
- “Directed triangle sides: 72; paired link edges: 36”;
- “All side pairings reciprocal: PASS”.

A saída também imprime a tabela completa (t,v) → classes de arestas nos três cantos. Trata-se de verificação combinatória do link, não de uma identificação geométrica dos rótulos periféricos.

## 6. Próxima etapa

Na Etapa 240, comparar o grafo de incidência reconstruído com a malha da Figura 2.3(b). Procurar isomorfismos de complexos triangulados que respeitem os rótulos dos tetraedros e as marcações μ,λ. Se houver mais de um, registrar o grupo de ambiguidades e identificar quais dados adicionais da Figura 2.1(c) eliminam as simetrias. Só então ler μ e λ como edge-paths explícitos.
