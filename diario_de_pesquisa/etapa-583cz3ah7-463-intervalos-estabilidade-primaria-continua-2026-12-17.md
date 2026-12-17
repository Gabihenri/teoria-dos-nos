# Etapa 583-CZ.3-AH.7.463 — intervalos exatos de estabilidade primária contínua

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

Para cada aresta do grafo ponderado auxiliar, qual é o intervalo real de perturbações isoladas em que a família completa de árvores geradoras mínimas permanece exatamente a família de base?

## Método matemático

Para cada árvore geradora (T), o custo primário após perturbar a aresta (e) por (delta) é
[
C_delta(T)=C_0(T)+delta,mathbf 1_{{ein T}}.
]
Se todas as árvores de base mínimas têm o mesmo indicador (sin{0,1}) para a aresta (e), a família permanece exatamente mínima enquanto, para toda árvore não mínima (T),
[
(C_0(T)-C_{min})+delta(mathbf 1_{{ein T}}-s)>0.
]
A interseção dessas desigualdades lineares fornece um intervalo aberto exato. Se a família mínima de base contém árvores com e sem (e), qualquer (delta
e0) separa seus custos e o conjunto completo de MSTs só é preservado em (delta=0).

Quando (e) está ausente de todas as MSTs de base, a estabilidade primária combinada com (w(e)+delta>0) implica também resposta secundária aditiva (Q_{min}(delta)=Q_{min}(0)+delta), pela AH.461.

## Implementação

- Verificador: `scripts/verify_stage583cz3ah7_463_continuous_mst_stability_intervals.py`
- Testes: `scripts/tests/test_stage583cz3ah7_463_continuous_mst_stability_intervals.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-463.yml`

O verificador enumera todas as árvores geradoras e calcula os limites críticos diretamente dos gaps primários exatos. Os limites são racionais/integer-valued para esta instância; não são estimativas numéricas.

## Relação com AH.460–461

A AH.460 verificou as quatro arestas excepcionais em seis perturbações inteiras. A AH.463 busca determinar o intervalo real completo em que a mesma família de MSTs permanece estável e, portanto, em que vale a lei aditiva secundária.

## Limites

O resultado é uma propriedade de estabilidade de uma otimização combinatória em um grafo ponderado auxiliar. Não demonstra equivalência de nós/enlaces nem produz um invariante topológico.

## Homologação

Pendente de execução integral e testes CI.
