# AH.7.718 — homotopia convexa das direções em cartas projetivas sobrepostas

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

A AH.717 fornece três cartas de projeção em janelas consecutivas de três segmentos. Esta etapa verifica se as direções de cartas vizinhas podem ser ligadas por uma homotopia linear convexa mantendo positividade estrita nos dois segmentos da sobreposição.

## Lema

Se (w_0,w_1\in\mathbb R^3) satisfazem (w_0\cdot d_j>0) e (w_1\cdot d_j>0) para cada vetor (d_j) de uma sobreposição, então
[
w(t)=(1-t)w_0+t w_1,quad 0\le t\le1,
]
também satisfaz (w(t)\cdot d_j>0) em toda a sobreposição. De fato,
[
w(t)\cdot d_j=(1-t)(w_0\cdot d_j)+t(w_1\cdot d_j)>0.
]
A prova é exata e não depende de aproximação numérica.

## Aplicação às cartas AH.717

### Primeira sobreposição: (d_2,d_3)

Direções:
[
w_1=(-9/4,-11/4,7/2),\quad
w_2=(0,-1/2,-2).
]
Produtos escalares:
[
(w_1\cdot d_2,w_1\cdot d_3)=(1,1),
]
[
(w_2\cdot d_2,w_2\cdot d_3)=(1,2).
]
Ambas as extremidades são estritamente positivas, logo a interpolação convexa permanece positiva.

### Segunda sobreposição: (d_3,d_4)

Direções:
[
w_2=(0,-1/2,-2),\quad
w_3=(-8,16,9).
]
Produtos escalares:
[
(w_2\cdot d_3,w_2\cdot d_4)=(2,1),
]
[
(w_3\cdot d_3,w_3\cdot d_4)=(7,7).
]
Novamente, a interpolação convexa permanece estritamente positiva.

## Implementação

Criados:
- `scripts/audit_projection_chart_direction_homotopy.py`
- `scripts/tests/test_projection_chart_direction_homotopy.py`

O auditor usa aritmética racional e verifica positividade nas duas direções extremas. Como cada produto escalar é afim no parâmetro (t), positividade nas extremidades certifica positividade para todo (t\in[0,1]). Workflow atualizado para push e pull request.

## Interpretação e limites

Foi demonstrada uma homotopia no espaço de direções de projeção, restrita a cada sobreposição de dois segmentos. Isso elimina uma incompatibilidade simples entre os cones de direções positivas das cartas vizinhas.

Não se trata de isotopia ambiente do arco: não foram construídos planos transversais, discos normais, tubos tridimensionais, uma trivialização normal compatível, nem um homeomorfismo de bola que fixe a fronteira. A homotopia das direções não garante por si só que os espessamentos das cartas se colem sem interseções. G2 permanece aberta.

## CI

CI Verify oriented tangle transcription, execução 51082454992, job 157730885649: Ran 214 tests in 32.168s, OK, conclusão success.
