# Etapa 252 — Formulação do isomorfismo marcado com a Figura 2.3(b) — 15/12/2026

## 1. Fonte visual e escopo

Foi reaberto o PDF de Ibarra, Mathews e Purcell, “On Geometric Triangulations of Double Twist Knots”, página impressa 5, Figura 2.3(b), referência pública:
https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

A figura mostra a vizinhança triangulada da cúspide da strand, com vértices geométricos rotulados por r, r′, x, y, p, triângulos rotulados por Δᵢʲ e direções periféricas μ e λ. A Tabela 2.2, na página anterior, fornece os mapas de emparelhamento dos tetraedros. A última linha da tabela repete tipograficamente Δ₄¹ para t=7; a figura exibe Δ₄², conforme a errata registrada na Etapa 248.

A Figura 2.3(b) é uma fonte gráfica de incidências, mas não imprime uma tabela textual completa que associe cada ocorrência de triângulo ao índice local v=1,2,3 nem lista edge-paths ordenados para μ e λ.

## 2. Dados combinatórios fixados

A Etapa 251 reconstruiu os 24 triângulos como ocorrências (t,v), t=0,…,7 e v=1,2,3. Para cada ocorrência, os três cantos são classes C₀,…,C₇ das arestas ideais globais.

Esses dados são fixos pela Tabela 2.2. O que falta é identificar, em cada rótulo de tetraedro Δᵢʲ, qual das três regiões triangulares da figura corresponde a v=1, v=2 ou v=3.

## 3. Espaço inicial de atribuições

Para cada tetraedro t, há três ocorrências gráficas com o mesmo rótulo Δᵢʲ. Antes de usar as incidências da figura, atribuir os índices locais 1,2,3 a essas três ocorrências admite até 3! permutações.

Como são oito tetraedros, o espaço bruto de atribuições locais tem cardinalidade:
\[
(3!)^8=6^8=1.679.616.
\]

Este número é apenas o tamanho do espaço inicial de busca, não o número de isomorfismos válidos. A maioria das atribuições pode ser eliminada pelas adjacências entre triângulos, pelos mapas de face, pelas identificações de vértices e pela orientação.

## 4. Condições necessárias para um isomorfismo marcado

Uma correspondência válida deve satisfazer simultaneamente:

1. **Rótulo do tetraedro:** cada triângulo gráfico atribuído a (t,v) deve pertencer ao rótulo Δᵢʲ associado a t, respeitando a correção Δ₄²↔t=7.
2. **Três cantos:** os três vértices do triângulo gráfico devem corresponder às três classes C_k indicadas na tabela da Etapa 251.
3. **Arestas compartilhadas:** dois lados gráficos identificados devem corresponder ao mesmo lado do link reconstruído pelos mapas de face.
4. **Identificações de vértices:** ocorrências gráficas de um mesmo vértice geométrico devem induzir uma partição compatível com as classes C₀,…,C₇.
5. **Orientação:** a ordem cíclica dos cantos deve ser compatível com a orientação induzida pela fronteira dos tetraedros truncados.
6. **Periodicidade e borda:** as identificações nas extremidades da faixa retangular devem ser respeitadas, sem tratar a repetição visual de rótulos como uma colagem por si só.

## 5. O que foi e o que não foi demonstrado

**Demonstrado nesta etapa:** a correspondência é um problema finito e explicitamente parametrizado por no máximo 1.679.616 atribuições locais antes das restrições de incidência. As condições necessárias de um isomorfismo marcado estão formalizadas.

**Ainda não realizado:** transcrição combinatória completa das 24 regiões gráficas com vértices ordenados; codificação das adjacências gráficas; enumeração e filtragem das atribuições; prova de existência ou unicidade do isomorfismo.

Não se atribui neste momento nenhum C_k a r, r′, x, y ou p. Tampouco se convertem as setas μ e λ em edge-paths.

## 6. Próximo passo técnico

A próxima etapa deve transcrever a Figura 2.3(b) como uma lista explícita de 24 triângulos gráficos, cada um com três vértices e três lados, incluindo as identificações da borda. Em seguida, um programa poderá testar as atribuições locais e verificar as condições acima.

A busca computacional só será considerada evidência de isomorfismo depois que a transcrição de entrada for auditada visualmente e cada solução for validada contra os mapas de face da Tabela 2.2.

## 7. Classificação

- **Tipo:** formalização de problema finito de isomorfismo combinatório marcado.
- **Resultado:** espaço bruto de busca de tamanho 6⁸ e critérios de compatibilidade.
- **Não é resultado:** contagem de isomorfismos válidos, identificação de vértices, ciclos periféricos ou interseção μ·λ.
- **Novidade:** não reivindicada; trata-se da reconstrução de uma triangulação publicada.
