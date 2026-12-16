# Etapa 583-CZ.3-D — custo exato da junção de caminhos de comprimento três

**Data:** 16/12/2026  
**Estado:** homologada por CI e auditoria do artefato.

## Objetivo

Testar a viabilidade de contar ciclos de comprimento oito decompondo cada ciclo em dois caminhos simples de comprimento três e duas arestas de fechamento. A etapa calcula exatamente o número de pares de extremos candidatos que uma junção direta teria de examinar, antes de verificar se o segundo caminho existe e antes de impor disjunção de vértices.

## Identidade combinatória

Se um caminho simples de comprimento três tem extremos (c_1) no lado das colunas e (r_1) no lado das linhas, um segundo caminho potencial teria extremos (c_2in N(r_1)) e (r_2in N(c_1)), fechando o ciclo com as arestas (c_1r_2) e (c_2r_1).

Para cada aresta central ((r,c)), os extremos dos caminhos de comprimento três são escolhidos em (N(r)\setminus\{c\}) e (N(c)\setminus\{r\}). A soma exata do número de pares de extremos candidatos é:

[
J=\sum_{(r,c)\in E}
\left(\sum_{x\in N(r)\setminus\{c\}}\deg(x)\right)
\left(\sum_{y\in N(c)\setminus\{r\}}\deg(y)\right).
]

A implementação calcula essa expressão em três passagens: graus e componentes; somas dos graus nas vizinhanças; soma final por aresta. A contagem não depende de aproximação.

## Resultados homologados

- Caminhos simples de comprimento três: 188.735.227.
- Pares de extremos candidatos para junção direta: **37.906.449.566**.
- Média de aproximadamente 200,8 pares candidatos por caminho de comprimento três.
- As quatro componentes com maior custo de junção concentram 18.680.212.326 candidatos, cerca de 49,2798% do total.

Quatro maiores contribuições de trabalho por componente:

| Candidatos |
|---:|
| 5.699.745.890 |
| 4.953.590.132 |
| 4.024.994.377 |
| 4.001.881.927 |

## Validação

- CI: `49733470358`, job `153204843476`.
- Artefato: `borromean-stage583cz3d-path3-endpoint-join-work`, ID `16969033439`.
- SHA-256 do ZIP: `5d8db90db6666aa6b6fdcd7c21ff5ab84210748b16a9b4f9a7a4fbb36075ad68`.
- SHA-256 do JSON extraído: `d03fdd9a34f1887f1343d3e782576d2047e35ce9dcaca008c9a57e3fbb7c18d8`.
- A fórmula e os totais foram reproduzidos em uma implementação local independente e coincidiram com o artefato da CI.

## Consequência algorítmica

A junção ingênua de caminhos de comprimento três não é uma boa estratégia: 37,9 bilhões de candidatos brutos são gerados antes dos testes caros de existência do segundo caminho e de disjunção dos oito vértices. A decomposição em componentes reduz a escala e localiza o custo, mas não resolve sozinha a explosão combinatória.

A próxima etapa deve evitar enumerar pares de extremos. A direção mais promissora é agregar caminhos por pares de extremos e explorar interseções de vizinhanças, ou usar uma multiplicação esparsa/semianel com filtros de disjunção. Qualquer fórmula agregada deve corrigir sobreposições de vértices e provar o fator de multiplicidade antes de ser usada como contagem de ciclos.

## Limites

O valor 37.906.449.566 é um número de candidatos de junção, não o número de ciclos simples de comprimento oito. Não é invariante de nó ou enlace e não retém os coeficientes da matriz em F5.
