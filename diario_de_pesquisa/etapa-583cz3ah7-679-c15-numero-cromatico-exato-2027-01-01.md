# AH.7.679-C15 — Número cromático exato dos grafos de adjacência

**Data:** 2027-01-01  
**Estado:** homologada computacionalmente; CI aprovada.

## Objetivo
Determinar o número cromático exato dos dois grafos simples de adjacência obtidos e auditados nas etapas AH.675–678. O cálculo combina um limite inferior por clique máxima com um limite superior por coloração gulosa; a etapa de decisão usa busca DSATUR com retrocesso e redução por simetria de cores.

## Resultados
- **Família transportada:** 48 vértices, 30 arestas. Limite inferior por clique: 5; limite superior guloso: 5. A coloração com 5 cores foi encontrada e validada. Portanto, `χ(G_t)=5`.
- **Família padrão:** 31 vértices, 156 arestas. Limite inferior por clique: 7; limite superior guloso: 7. A coloração com 7 cores foi encontrada e validada. Portanto, `χ(G_s)=7`.

Como os limites inferior e superior coincidem em cada caso, não foi necessário testar valores intermediários: a própria clique de tamanho 5 ou 7 impede uma coloração com menos cores, e a coloração construída atinge o limite.

## Interpretação e limites
Os números cromáticos distinguem os dois grafos finitos de adjacência nesta representação. A conclusão é combinatória e depende da construção dos grafos já documentada. Não se trata, sem demonstração adicional de invariância apropriada, de um invariante do complemento topológico. Não prova equivalência ou não-equivalência topológica global e não determina a classe pertinente de torção de Whitehead em C15, que permanece aberta.

## Reprodutibilidade
Verificador: `verificadores/ah7679_c15_chromatic_number.py`.  
Workflow: `.github/workflows/ah7679-c15-chromatic-number.yml`.  
CI: [53096680174](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53096680174), concluída com sucesso em 2027-01-01. A execução também repetiu com sucesso a auditoria independente de Cramer usada para reconstruir os grafos de entrada.
