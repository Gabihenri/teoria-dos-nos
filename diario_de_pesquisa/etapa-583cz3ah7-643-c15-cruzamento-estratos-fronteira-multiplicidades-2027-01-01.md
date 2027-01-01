# AH.7.643-C15 — cruzamento entre estratos de fronteira e multiplicidades de incidência

**Data:** 01/01/2027  
**Status:** homologada computacionalmente  
**CI:** `53078413373` — job `164362119094` concluído com sucesso.

## Objetivo

Cruzar, nos 67 vértices comuns identificados em AH.640, o número de faces da fronteira do domínio adaptado incidentes em cada vértice com a igualdade ou diferença entre as multiplicidades de incidência dos dois scaffolds, conforme AH.641–AH.642.

## Método

O verificador `verificadores/ah7643_c15_boundary_multiplicity_crosstab.py` reutiliza as enumerações exatas de vértices de posto quatro e as multiplicidades dos dois arranjos. Para cada vértice comum, conta as coordenadas de fronteira no domínio adaptado e compara as multiplicidades transportada e padrão M3. A execução usa aritmética racional exata e verifica as reconciliações globais.

## Resultado

| Faces de fronteira incidentes | Multiplicidades iguais | Diferentes | Total |
|---:|---:|---:|---:|
| 0 | 0 | 3 | 3 |
| 1 | 0 | 12 | 12 |
| 2 | 2 | 23 | 25 |
| 3 | 3 | 17 | 20 |
| 4 | 4 | 3 | 7 |
| **Total** | **9** | **58** | **67** |

A tabela reconcilia os 67 vértices comuns: 9 têm multiplicidades iguais e 58 têm multiplicidades diferentes. Nos estratos com zero ou uma face incidente, não há igualdade; nos estratos com duas, três e quatro faces, as igualdades são respectivamente 2, 3 e 4.

## Interpretação e limites

A comparação mostra que a diferença de multiplicidade não está restrita a um único estrato de fronteira. Os quatro vértices comuns incidentes às quatro faces de fronteira apresentam multiplicidades iguais, enquanto três dos sete vértices desse estrato apresentam multiplicidades diferentes.

**Conclusão demonstrada computacionalmente:** a tabela cruzada exata satisfaz as contagens por estrato e os totais globais das etapas anteriores.

**Limite:** trata-se exclusivamente dos vértices comuns finitos enumerados e das multiplicidades locais dos hiperplanos considerados. O resultado não determina o poset completo de faces, as colagens globais, nem prova equivalência ou não equivalência topológica dos espaços.

## Reprodutibilidade

- Verificador: `verificadores/ah7643_c15_boundary_multiplicity_crosstab.py`
- Workflow: `.github/workflows/ah7643-c15-boundary-multiplicity-crosstab.yml`
- CI: `53078413373` — sucesso.
