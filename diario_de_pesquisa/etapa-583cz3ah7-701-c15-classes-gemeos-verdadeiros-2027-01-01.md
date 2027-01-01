# AH.7.701-C15 — classes de gêmeos verdadeiros

**Data:** 01/01/2027  
**CI:** [53108840111](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53108840111) — sucesso  
**Escopo:** núcleo bipartido de incidência padrão sem pontes.

## Objetivo
Classificar as classes de vértices do lado L com vizinhanças idênticas no lado separador S, sem pressupor que exista apenas uma classe.

## Resultados certificados
A CI identificou exatamente três classes:
- Classe de tamanho 4, grau 3, vizinhança {S0,S1,S2}.
- Classe de tamanho 5, grau 2, vizinhança {S1,S2}.
- Classe de tamanho 6, grau 2, vizinhança {S0,S2}.

As classes particionam os 15 vértices do lado L. A classe de quatro vértices é a única adjacente aos três vértices separadores.

## Interpretação e limites
O resultado corrige a hipótese inicial de unicidade da classe de gêmeos. Há três classes de gêmeos verdadeiros, definidas por três padrões distintos de vizinhança. Isso é uma propriedade do grafo finito de incidência, não uma afirmação sobre equivalência topológica ou torção de Whitehead.

## Reprodutibilidade
Verificador: `verificadores/ah7701_c15_true_twin_class.py`  
Workflow: `.github/workflows/ah7701-c15-true-twin-class.yml`  
Run: [53108840111](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53108840111).

**Conclusão:** AH.7.701-C15 homologada após CI bem-sucedida.
