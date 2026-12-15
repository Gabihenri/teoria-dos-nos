# Etapa 236 — Identificação combinatória das três cúspides — 15/12/2026

## 1. Objetivo

Identificar, para além das contagens 4, 4 e 24 da Etapa 229, quais ocorrências de vértices ideais dos oito tetraedros pertencem a cada cúspide, e relacionar essas classes com a descrição geométrica da fonte primária.

## 2. Dados da triangulação e convenção

A Tabela 2.2 de Ibarra–Mathews–Purcell nomeia os quatro tetraedros do primeiro octaedro como Δ₁¹,…,Δ₄¹ (índices computacionais 0,1,2,3) e os quatro do segundo como Δ₁²,…,Δ₄² (índices 4,5,6,7).

Em cada tetraedro, os vértices locais são 0,1,2,3. A relação de equivalência de vértices é gerada pelas 32 identificações de faces, usando as permutações completas da Tabela 2.2.

## 3. Resultado explícito das classes

A aplicação das identificações produz exatamente as três classes:

C₁ = {(0,0),(1,0),(2,0),(3,0)},

C₂ = {(4,0),(5,0),(6,0),(7,0)},

Cₛ = {(t,v): t=0,…,7, v∈{1,2,3}}.

Aqui (t,v) significa o vértice local v do tetraedro t. Logo C₁ contém o vértice local 0 dos quatro tetraedros do primeiro octaedro; C₂ contém o vértice local 0 dos quatro tetraedros do segundo octaedro; Cₛ contém os outros três vértices de cada um dos oito tetraedros.

As cardinalidades são 4, 4 e 24, respectivamente. A descrição textual e a Figura 2.3 da fonte identificam as duas primeiras regiões como as cúspides dos dois crossing circles, cada uma encontrada em quatro tetraedros, e a terceira como a cúspide da strand, encontrada nos 24 cantos restantes.

A correspondência de C₁,C₂ com os nomes físicos dos dois crossing circles pode ser mantida como primeiro/segundo octaedro até fixarmos uma rotulagem orientada do diagrama. Não atribuímos nomes K₁,K₂,K₃ arbitrariamente.

## 4. O que isso resolve e o que não resolve

Resolvido: a ambiguidade da Etapa 235 quanto a qual toro é o toro da strand: é o link da classe Cₛ, com 24 triângulos; os dois links de quatro triângulos são os toros dos crossing circles.

Ainda não resolvido: os ciclos edge-path de meridiano e longitude em cada toro. A classe de vértices identifica a cúspide, mas não escolhe uma curva essencial no toro. A Figura 2.3(B) da fonte mostra meridiano μ e longitude λ no cusp neighborhood da strand; para converter o desenho em cadeias inteiras precisamos extrair a sequência ordenada de arestas/triângulos e suas identificações. Para os crossing circles, a fonte discute as regiões de duas pontas e suas colagens na Figura 2.4; a marcação também precisa ser convertida em edge-paths na triangulação exata da Tabela 2.2.

Não inferimos ciclos a partir apenas dos números de Euler ou da quantidade de triângulos.

## 5. Auditoria computacional

O script scripts/borromean_ideal_triangulation_audit.py foi ampliado para comparar as classes de vértices obtidas pelo DSU com as três classes explícitas acima. Asserções novas exigem igualdade exata dos conjuntos de pares (tetraedro, vértice local), além das verificações pré-existentes de reciprocidade, orientação, classes de arestas e valências.

A modificação do script foi registrada, mas sua execução após a alteração ainda não foi confirmada nesta etapa. Portanto, o resultado de classes explícitas é apresentado como cálculo combinatório derivado das permutações da Tabela 2.2 e codificado para verificação reproduzível; não declaramos a nova execução como aprovada.

## 6. Referências

- D. Ibarra, D. V. Mathews e J. S. Purcell, “On Geometric Triangulations of Double Twist Knots”, seção 2.1, Tabela 2.2 e Figura 2.3, arXiv:2504.09901. https://arxiv.org/abs/2504.09901
- Fonte PDF dos autores, páginas 4–5: https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

A triangulação é importada da literatura. A identificação das classes de vértices é uma consequência combinatória auditável dos emparelhamentos; não reivindicamos novidade topológica.

## 7. Próxima etapa

Etapa 237: extrair a marcação periférica em edge-paths. Começar pela cúspide da strand Cₛ, pois a Figura 2.3(B) indica explicitamente μ,λ. Ler a sequência de triângulos e arestas da figura e traduzir cada aresta para uma ocorrência do link de vértice, aplicando os mapas de face. Verificar que os caminhos são ciclos fechados, primitivos e têm interseção algébrica ±1. Depois repetir o procedimento para as duas cúspides dos crossing circles usando as Figuras 2.3(A) e 2.4. Se a figura não codificar uma sequência única, registrar a ambiguidade e buscar a construção de comparação com a apresentação de Wirtinger.
