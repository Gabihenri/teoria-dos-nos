# Etapa 583-CZ.3-AH.7.465 — estrutura de transição de uma única mudança

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

Quantas vezes a família completa de árvores geradoras mínimas pode mudar quando apenas o peso de uma aresta é perturbado por um parâmetro real `delta`?

## Teorema de uma única transição

Para uma aresta fixa (e), o custo de qualquer árvore geradora é
[
C_\delta(T)=C_0(T)+\delta\mathbf 1_{\{e\in T\}}.
]
Separem-se as árvores em duas classes: as que contêm (e) e as que não contêm (e). Dentro de cada classe, a inclinação é comum; portanto, os menores custos das classes são duas funções afins:
[
A_1+\delta,qquad A_0.
]
A função objetivo global é o mínimo dessas duas retas. Assim, existe no máximo um valor crítico
[
\delta_*=A_0-A_1,
]
no qual as duas classes empatam. À esquerda e à direita, uma classe domina; no ponto crítico, a família completa de MSTs é a união das famílias minimizantes das duas classes.

A prova é direta e vale para qualquer grafo finito ponderado em que existam árvores geradoras nas duas classes. A enumeração computacional verifica a aplicação à instância concreta, lista as famílias concorrentes e calcula os escores secundários no evento.

## Implementação

- Verificador: `scripts/verify_stage583cz3ah7_465_one_switch_transition_structure.py`
- Testes: `scripts/tests/test_stage583cz3ah7_465_one_switch_transition_structure.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-465.yml`

## Relação com AH.463–464

A AH.463 localizou o intervalo de estabilidade em torno de `delta=0`. A AH.464 examina os eventos nas fronteiras desse intervalo. A AH.465 organiza o quadro global: para cada aresta, há no máximo um ponto de transição em toda a reta real, pois o custo é o mínimo de duas funções afins.

## Limites epistemológicos

A conclusão é sobre a otimização de árvores geradoras no grafo auxiliar. Não descreve uma transformação de nó ou enlace, não prova equivalência topológica e não define invariante topológico.

## Resultado computacional e homologação

A enumeração exata confirmou 18 transições, uma por aresta, em grafo com 8 vértices e 18 arestas. Os valores críticos distintos são \(-4,-2,-1,0,1,2\). A maior família de MSTs no ponto crítico tem 8 árvores (aresta \((0,6)\)). Em todos os 18 casos, a família no ponto crítico é a união disjunta das famílias minimizantes dos dois lados.

**Homologada** na CI `50107242658`: cálculo, artefato e testes unitários aprovados.
