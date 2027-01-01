# AH.7.725-C15 — invariantes e órbitas das componentes sob as 384 isometrias

**Data:** 2027-01-01  
**Estado:** homologada computacionalmente pelo CI 53119847704.

## Objetivo

Recalcular os invariantes das componentes conexas não triviais dos grafos de interseção por pares, sob a convenção correta de fronteira do cubo unitário, e determinar as imagens de cada componente sob as 384 isometrias assinadas do cubo (24 permutações de coordenadas × 16 escolhas de sinais).

## Dados de entrada e convenção

A rotina reutiliza a construção geométrica racional e a convenção corrigida de fronteira unitária certificadas em AH.675. A auditoria anterior mostrou que a convenção herdada de AH.657 não representa as faces do cubo unitário: ela altera os grafos e não deve ser misturada aos resultados corrigidos.

Os grafos completos de referência têm:
- família transportada: 48 vértices, 30 arestas, 39 componentes; uma componente não trivial de 10 vértices e 38 vértices isolados;
- família padrão: 31 vértices, 156 arestas, 9 componentes; uma componente não trivial de 23 vértices e 8 vértices isolados.

## Invariantes recalculados

| Invariante da componente não trivial | Transportada | Padrão |
|---|---:|---:|
| Vértices | 10 | 23 |
| Arestas | 30 | 156 |
| Número de componentes | 1 | 1 |
| Posto do ciclo | 21 | 134 |
| Pontes | 0 | 0 |
| Pontos de articulação | 0 | 0 |
| Blocos biconexos | 1 | 1 |
| Tamanho do bloco (vértices, arestas) | (10, 30) | (23, 156) |

Histogramas de graus:
- transportada: {3:1, 4:1, 5:3, 7:2, 8:3};
- padrão: {3:1, 6:1, 9:1, 10:1, 11:1, 13:4, 14:4, 15:3, 16:4, 17:1, 19:1, 20:1}.

## Ação das 384 isometrias

Para cada componente, o verificador construiu a imagem do grafo sob cada permutação de coordenadas e cada escolha de sinais, canonicalizou os pares de vértices/arestas e contou as imagens distintas. Os invariantes foram conferidos em todas as 384 transformações.

| Componente | Imagens distintas | Estabilizador | Produto |
|---|---:|---:|---:|
| Transportada | 384 | 1 | 384 |
| Padrão | 384 | 1 | 384 |

Logo, a ação é livre em cada uma das duas componentes enquanto grafo rotulado pela geometria transformada: nenhuma isometria não identidade preserva a componente-base como conjunto de vértices e arestas.

## Escopo e limites

**Resultado demonstrado computacionalmente:** invariantes combinatórios e órbitas/estabilizadores das duas componentes dos grafos finitos, sob a ação enumerada das 384 isometrias assinadas.

**Não demonstrado:** equivalência ou inequivalência topológica dos espaços/complementos associados, nem valor ou trivialidade da classe de Whitehead de C15. A ação sobre grafos finitos não substitui a construção de equivalência homotópica simples nem o cálculo da torção em (Wh(C_{15})).

## Reprodutibilidade

- Verificador: `verificadores/ah7725_c15_component_isometry_orbits.py`.
- Workflow: [AH.7.725-C15](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53119847704).
- Resultado: job `verify` concluído com `success`.
- Commit de correção do verificador: `660fcc881e338a3f146271d1560ca34fb1ebbe11`.
- Commit que acionou a execução aprovada: `8f86af739a2b6de3bdd753a458cba027320e8178`.

## Próximo problema

Separar a simetria combinatória dos grafos da informação topológica da colagem: construir o mapa explícito que relaciona os complexos/pares geométricos à apresentação celular pertinente e determinar se há dados suficientes para calcular a classe em (Wh(C_{15})). Não inferir a classe a partir da órbita trivial do grafo; exigir cadeia de equivalências e matriz de torção verificável.
