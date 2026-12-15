# Etapa 246 — Restrições geométricas para as classes de vértices do toro da strand — 15/12/2026

## 1. Fontes examinadas

Foram confrontadas:
- Figura 2.1(c), que mostra o octaedro truncado triangulado e os rótulos geométricos r, r′, x, y, p;
- Figura 2.3(b), que mostra a triangulação da cúspide da strand, os rótulos Δᵢʲ e as direções μ, λ;
- Tabela 2.2, que fornece os face pairings dos oito tetraedros.

Fonte primária: Ibarra, Mathews e Purcell, “On Geometric Triangulations of Double Twist Knots”, pp. 4–5.
PDF: https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

## 2. Dado combinatório já certificado

A reconstrução da Tabela 2.2 produz oito classes globais de arestas ideais, que são os oito vértices do link triangular da cúspide da strand. O script atual registra os graus:
- classes 0,1,6,7: grau 6;
- classes 3,5: grau 8;
- classes 2,4: grau 16.

O perfil ordenado é (6,6,6,6,8,8,16,16). A soma dos graus é 72, igual a duas vezes o número de arestas do link (36). Esta contagem é derivada da reconstrução combinatória e está codificada no script; não foi reexecutada nesta etapa.

## 3. Restrição visual obtida

A Figura 2.1(c) explicita cinco tipos de rótulos geométricos para arestas/posições do octaedro truncado: r, r′, x, y e p. A Figura 2.3(b) mostra a incidência desses rótulos no toro da strand. O perfil de graus oferece uma restrição útil para procurar a correspondência entre as oito classes combinatórias e as ocorrências geométricas dos rótulos.

Entretanto, não é legítimo atribuir automaticamente:
- as classes de grau 16 a p;
- as classes de grau 8 a x;
- as classes de grau 6 a r, r′ ou y.

Essa correspondência parece visualmente plausível em parte, mas grau de vértice é um invariante insuficiente para determinar rótulo. Classes distintas podem ter o mesmo grau, e a figura contém identificações de lados e ocorrências repetidas. A atribuição exige comparar a incidência completa dos triângulos e a orientação dos lados, não apenas o grau.

## 4. Formulação correta do próximo teste

Defina o complexo de link combinatório L com:
- vértices C₀,…,C₇, as classes de arestas ideais;
- 24 faces triangulares (t,v), com t∈{0,…,7} e v∈{1,2,3};
- 36 arestas após os pareamentos de lados da Tabela 2.2.

O problema restante é encontrar um isomorfismo marcado entre L e a triangulação desenhada na Figura 2.3(b), sujeito a:
1. preservar o rótulo de tetraedro Δᵢʲ ↔ t, já fixado na Etapa 245;
2. preservar as incidências de arestas e vértices;
3. preservar as identificações indicadas pelos rótulos geométricos r,r′,x,y,p;
4. preservar a orientação local induzida pelos mapas de face;
5. respeitar a distinção entre as três ocorrências (t,1),(t,2),(t,3).

A solução pode ser obtida por enumeração finita de atribuições dos índices locais, seguida de teste de isomorfismo de complexos triangulados com rótulos. Uma solução única só poderá ser afirmada se a enumeração demonstrar unicidade; caso contrário, devem ser reportadas todas as soluções ou a ambiguidade residual.

## 5. Conclusão e classificação

- **Confirmado pela fonte:** a Figura 2.1(c) fornece os rótulos geométricos; a Figura 2.3(b) mostra a triangulação da cúspide; a Tabela 2.2 especifica as colagens dos tetraedros.
- **Confirmado pelo modelo combinatório prévio:** oito classes de vértices no link, com perfil de graus (6,6,6,6,8,8,16,16).
- **Restrição nova de método:** grau pode filtrar candidatos, mas não identifica sozinho rótulos geométricos.
- **Não realizado:** enumeração de isomorfismos marcados, correspondência final classe↔rótulo, edge-paths periféricos ou cálculo de μ·λ.

Esta etapa estabelece o problema finito de correspondência e evita uma atribuição baseada apenas em semelhança visual. Não reivindica novidade matemática.
