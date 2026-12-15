# Etapa 238 — Correspondência entre rótulos geométricos e vértices locais — 15/12/2026

## 1. Objetivo

Examinar conjuntamente a Figura 2.1(c), a Tabela 2.2 e a Figura 2.3(b) de Ibarra–Mathews–Purcell para determinar se os rótulos geométricos r, r′, p, x, y podem ser associados sem ambiguidade aos índices locais 0,1,2,3 dos tetraedros da triangulação de oito tetraedros.

## 2. Evidência primária

A Figura 2.1(c), página impressa 4, apresenta o octaedro truncado e seus rótulos geométricos r, r′, p, x, y. A Tabela 2.2 na mesma página apresenta os emparelhamentos das faces na convenção de Regina, com vértices locais 0,1,2,3. A legenda e o texto dizem que a subdivisão dos vértices ideais truncados é a ilustrada na Figura 2.1(c).

A Figura 2.3(b), página impressa 5, apresenta a triangulação do toro cuspídeo da strand, com triângulos rotulados pelos tetraedros e com as direções μ e λ indicadas.

Fonte: D. Ibarra, D. V. Mathews e J. S. Purcell, “On Geometric Triangulations of Double Twist Knots”, seção 2.1, Figuras 2.1 e 2.3, Tabela 2.2, https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf.

## 3. Resultado da leitura cruzada

A fonte fornece três camadas de informação distintas:

1. A Tabela 2.2 especifica exatamente como os índices locais 0,1,2,3 são transportados nas colagens de faces.
2. A Figura 2.1(c) identifica geometricamente os vértices do octaedro truncado pelos rótulos r, r′, p, x, y, mas não imprime os índices locais 0,1,2,3 junto a cada vértice.
3. A Figura 2.3(b) mostra a triangulação do toro da strand, identifica os triângulos por tetraedro e marca as direções μ e λ; contudo, a figura não fornece uma tabela textual que associe cada canto desenhado (cada vértice de cada triângulo) ao índice local 1,2 ou 3.

Portanto, as figuras fornecem a informação geométrica e a tabela fornece as permutações locais, mas a identificação combinatória precisa exige transcrever as incidências gráficas entre os triângulos da Figura 2.3(b) e as arestas/faces da Figura 2.1(c). Não basta ler os nomes dos tetraedros: um mesmo tetraedro aparece em vários triângulos da cúspide, um para cada vértice ideal da strand.

## 4. Restrição já conhecida

Pela Etapa 236, a classe de vértices ideais da strand é C_s={(t,v): t=0,…,7, v=1,2,3}, enquanto os dois vértices de crossing-circle cusp são as classes locais v=0 nos tetraedros 0–3 e 4–7, respectivamente. Assim, em cada tetraedro, a tarefa de rotulagem se reduz a identificar qual dos três índices locais 1,2,3 corresponde a cada canto da figura da cúspide.

Essa redução é útil, mas ainda não escolhe uma bijeção entre {1,2,3} e os rótulos geométricos em cada tetraedro. A orientação do desenho e as colagens de faces devem fixar essa escolha.

## 5. Estado do cálculo

Não foi produzida nesta etapa uma tabela completa (tetraedro, índice local) ↔ rótulo geométrico, nem uma lista de arestas orientadas para μ ou λ. Não foram calculados os vetores de homologia periférica ou o determinante de interseção.

A lacuna foi estreitada: não falta a fonte da triangulação nem a identificação da cúspide; falta a transcrição de incidências locais da representação gráfica e sua compatibilização com os mapas da Tabela 2.2. Qualquer atribuição direta de índices locais baseada apenas na posição visual dos rótulos seria uma hipótese não auditada.

## 6. Próximo procedimento

Na Etapa 239, construir uma tabela de incidência para cada um dos oito tetraedros. Para cada um dos três cantos da strand, registrar os três germes de aresta que formam os vértices do triângulo de link e identificar a face de tetraedro que contém cada lado. Em seguida, impor as permutações da Tabela 2.2 e verificar consistência global. Se restarem simetrias, enumerá-las e determinar quais preservam a orientação e os rótulos geométricos. Só depois converter μ e λ em edge-paths e calcular suas classes.