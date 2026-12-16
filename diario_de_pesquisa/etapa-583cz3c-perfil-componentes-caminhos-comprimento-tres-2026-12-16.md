# Etapa 583-CZ.3-C — perfil de componentes e caminhos simples de comprimento três

**Data:** 16/12/2026  
**Estado:** homologada por CI e auditoria do artefato.

## Objetivo

Investigar uma decomposição estrutural alternativa para o problema dos ciclos simples de comprimento oito no grafo bipartido de incidência derivado da fonte 583-CC. A etapa não pretende contar ciclos de comprimento oito; mede componentes conexas e caminhos simples de comprimento três, candidatos a uma estratégia de junção por blocos.

## Método exato

A implementação `scripts/borromean_stage583cz3c_component_path3_profile.py` executa duas passagens sobre a fonte comprimida:

1. Reconstrói os graus e as componentes conexas por disjoint-set union (DSU), validando a sequência de linhas e o total de arestas.
2. Para cada aresta bipartida (r,c), soma `(deg(r)-1)*(deg(c)-1)`. Cada escolha determina um caminho simples de três arestas com aquela aresta como aresta central. Como cada caminho tem uma única aresta central e um extremo em cada lado da bipartição, cada caminho não orientado é contado exatamente uma vez.

A fonte é fixada pelo SHA-256 gzip `ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215`.

## Resultados homologados

- Linhas: 1.629.156.
- Colunas: 791.676.
- Arestas: 2.984.225.
- Componentes incluindo isolados: 647.441.
- Vértices isolados: 606.732.
- Componentes não isoladas: 40.709.
- Caminhos simples não orientados de comprimento três: **188.735.227**.
- Grau máximo: 56 no lado das equações e 40 no lado das incógnitas.

Quatro maiores componentes:

| Vértices | Arestas | Caminhos simples de comprimento 3 |
|---:|---:|---:|
| 102.743 | 240.668 | 26.626.772 |
| 109.231 | 240.468 | 21.885.534 |
| 76.763 | 183.524 | 21.813.013 |
| 50.783 | 126.380 | 16.483.608 |

As quatro componentes concentram 86.808.927 caminhos, aproximadamente 45,9951% do total.

## Validação independente

A CI `49733122115` concluiu com sucesso (job `153203717726`). O artefato `borromean-stage583cz3c-component-path3-profile` (ID `16968502691`) foi baixado e inspecionado.

- SHA-256 do ZIP: `8926bae6004a04cf5a4fd2d86c8400813fe924badf44a4322a606b283fafce72`.
- SHA-256 do JSON extraído: `9d24ad471afeaabd27195a718b0a12e84f2949b17fd01108348b160c78daf212`.

Os resultados foram reproduzidos localmente a partir da mesma fonte, com uma implementação de análise DSU e graus, e conferem com o artefato.

## Consequência para a estratégia dos ciclos 8

A decomposição por componentes é obrigatória: ciclos não atravessam componentes distintas. As quatro maiores componentes concentram cerca de 46% dos caminhos de comprimento três, então o trabalho futuro deve ser paralelo por componente e deve explorar subestruturas internas, sem materializar os 188 milhões de caminhos globalmente.

O perfil também mostra que uma estratégia global monolítica desperdiça esforço em 606.732 vértices isolados e em dezenas de milhares de componentes menores. O próximo ensaio deve medir a distribuição de caminhos e candidatos por componente, e testar uma junção em memória limitada nas quatro maiores componentes, com validação exaustiva em componentes pequenas.

## Limites

Este censo não é uma contagem de ciclos de comprimento oito. Não é invariante de nó ou enlace e não conserva os valores dos coeficientes em F5; descreve apenas o grafo de incidência sem rótulos.
