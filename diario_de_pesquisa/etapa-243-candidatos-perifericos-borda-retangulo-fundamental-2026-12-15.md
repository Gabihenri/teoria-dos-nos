# Etapa 243 — Candidatos periféricos pela borda do retângulo fundamental — 15/12/2026

## 1. Fonte examinada

Foi inspecionada a imagem da Figura 2.3(b) do artigo de Ibarra, Mathews e Purcell, “On Geometric Triangulations of Double Twist Knots”, p. 5, junto da Tabela 2.2 (p. 4).

Fonte primária: https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

A figura mostra um retângulo triangulado para a cúspide da strand, com a direção μ indicada verticalmente junto ao lado esquerdo e λ indicada horizontalmente junto ao lado inferior.

## 2. Candidatos topológicos

A leitura do retângulo sugere os seguintes candidatos para representantes periféricos:

- μ: caminho no lado vertical esquerdo do retângulo, orientado para cima;
- λ: caminho no lado horizontal inferior, orientado para a direita.

Esses caminhos são candidatos de fronteira do domínio fundamental, não ainda ciclos celulares certificados no quociente semissimplicial. Para que cada caminho se torne um laço no toro, é necessário confirmar que as identificações dos lados opostos identificam seus extremos de modo compatível. A Figura 2.3(b), isoladamente, não fornece uma tabela textual completa dessas identificações.

## 3. Interseção algébrica: resultado condicional

Se as identificações da faixa forem as usuais de um domínio fundamental de toro e se os dois lados indicados representarem os geradores periféricos, então os caminhos vertical e horizontal se encontram uma vez no vértice de canto do polígono. Após deslocamento transversal dos representantes para o interior, obtém-se uma única interseção transversal.

Consequentemente, sob essa hipótese de colagem e com orientações compatíveis,

\[
|[\mu]\cdot[\lambda]|=1.
\]

O sinal da interseção depende da orientação escolhida para o toro e da convenção de ordem dos fatores. A figura indica μ para cima e λ para a direita, mas a orientação global da superfície e os mapas de colagem ainda precisam ser fixados no modelo combinatório. Portanto, esta etapa registra apenas o valor absoluto condicional, não uma computação independente da matriz de interseção do complexo semissimplicial.

## 4. O que ainda falta para transformar os candidatos em edge-paths

1. Transcrever todos os vértices e arestas do contorno esquerdo e inferior da figura, preservando subdivisões.
2. Recuperar os mapas de identificação dos lados opostos do retângulo a partir da construção geométrica da cúspide.
3. Confirmar que as extremidades de cada caminho candidato são identificadas no quociente.
4. Associar cada aresta geométrica à ocorrência correspondente no link reconstruído a partir da Tabela 2.2, isto é, a uma aresta entre triângulos (t,v).
5. Transportar os caminhos ao complexo semissimplicial por flags e verificar diretamente que são ciclos e que a interseção algébrica é ±1.

Não se deve substituir o passo 4 por uma escolha arbitrária entre os três índices locais v=1,2,3.

## 5. Conclusão e classificação

- **Observado na fonte:** μ aponta na direção vertical e λ na horizontal; a figura usa um domínio retangular triangulado.
- **Candidato geométrico:** lado esquerdo orientado para cima para μ; lado inferior orientado para a direita para λ.
- **Dedução condicional:** se esses lados forem geradores fechados após as identificações usuais do retângulo, a interseção algébrica tem valor absoluto 1.
- **Não demonstrado nesta etapa:** as identificações exatas dos extremos, os edge-paths completos no 1-esqueleto do toro e o transporte para o complexo semissimplicial.

A etapa reduz a tarefa a uma verificação combinatória das identificações de borda e do mapa entre a figura e as ocorrências (t,v). Não estabelece uma nova contribuição matemática nem resolve a comparação entre o modelo de Fox e o modelo de Alexander–Whitney.
