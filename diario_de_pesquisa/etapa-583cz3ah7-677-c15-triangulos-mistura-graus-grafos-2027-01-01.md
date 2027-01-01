# AH.7.677-C15 — triângulos e mistura de graus nos grafos de adjacência

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente no escopo dos grafos finitos.  
**Verificador:** `verificadores/ah7677_c15_graph_triangle_mixing_invariants.py`  
**Workflow/CI:** [53095673426](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53095673426) — sucesso.  
**Commit do verificador corrigido:** `abaa25a525ddd19aa723c1fb7814f9a53f1ac13c`.

## Resultados

| Invariante | Família transportada | Família padrão |
|---|---:|---:|
| Componentes (tamanhos) | 10 e 38 isolados | 23 e 8 isolados |
| Triângulos | 34 | 465 |
| Wedges (pares de arestas incidentes) | 165 | 2.122 |
| Wedges fechados | 102 | 1.395 |
| Transitividade global | 0,618181818182 | 0,65739868049 |

A distribuição de incidências triangulares por vértice foi:

- Transportada: `{0:38, 1:1, 4:1, 8:4, 15:2, 16:1, 19:1}`.
- Padrão: `{0:8, 3:1, 12:1, 26:1, 32:1, 40:2, 44:1, 47:1, 57:2, 59:1, 66:1, 67:2, 68:2, 76:1, 78:1, 87:1, 88:1, 90:1, 104:1, 119:1}`.

Os histogramas completos de pares de graus nas arestas são produzidos pelo verificador e ficam preservados no log da CI. O certificado confere as identidades de contagem: a soma das incidências triangulares ponderadas é três vezes o número de triângulos; a soma do histograma de pares de graus é o número de arestas.

## Correção de implementação

A primeira execução falhou numa asserção de controle que somava frequências sem ponderá-las pelo número de triângulos incidentes. A identidade foi corrigida para `sum(k * frequência_k)`. A execução subsequente passou nos dois grafos. O erro estava na asserção do verificador, não nos grafos de entrada.

## Interpretação e limites

Os dois grafos apresentam transitividades globais diferentes, sendo maior no grafo padrão. O número de triângulos e a distribuição de incidências também diferem. Isso distingue os grafos finitos sob os dados analisados, mas não prova equivalência ou não-equivalência dos objetos topológicos subjacentes, nem identifica a classe de Whitehead pertinente a C15. Essa questão permanece aberta.

