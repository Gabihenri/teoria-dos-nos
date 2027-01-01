# AH.7.680-C15 — Número de independência e conjuntos máximos

**Data:** 2027-01-01  
**Estado:** homologada computacionalmente; CI aprovada.

## Objetivo
Determinar exatamente o número de independência e a quantidade de conjuntos independentes máximos dos dois grafos simples de adjacência. O verificador decompõe cada grafo em componentes conexas e resolve cada componente por programação dinâmica com memoização sobre máscaras de vértices.

## Resultados
- **Família transportada:** 48 vértices, 30 arestas; uma componente não trivial de 10 vértices e 38 vértices isolados. A componente de 10 vértices tem número de independência 5 e um único conjunto independente máximo. Portanto, `α(G_t)=43`, com exatamente **1** conjunto independente máximo.
- **Família padrão:** 31 vértices, 156 arestas; uma componente não trivial de 23 vértices e 8 vértices isolados. A componente de 23 vértices tem número de independência 7 e um único conjunto independente máximo. Portanto, `α(G_s)=15`, com exatamente **1** conjunto independente máximo.

O verificador construiu testemunhas com 43 e 15 vértices, respectivamente, e confirmou que não há arestas internas em cada testemunha. A contagem global é o produto das contagens nas componentes, pois conjuntos independentes máximos de componentes disjuntas combinam-se independentemente.

## Interpretação e limites
Os valores distinguem o tamanho máximo de conjuntos independentes nos dois grafos finitos. A unicidade também é uma propriedade combinatória da representação construída. Não se conclui que esses dados sejam invariantes do complemento topológico; não demonstram equivalência ou não-equivalência topológica global e não determinam a classe pertinente de torção de Whitehead em C15, que permanece aberta.

## Reprodutibilidade
Verificador: `verificadores/ah7680_c15_independence_invariants.py`.  
Workflow: `.github/workflows/ah7680-c15-independence-invariants.yml`.  
CI: [53097100171](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53097100171), concluída com sucesso em 2027-01-01.
