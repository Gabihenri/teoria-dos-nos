# Etapa 369 — Simetria e limite inferior para cruzamentos com o eixo — 15/12/2026

## Pergunta

O que a matriz de ligações e a simetria de ordem três obrigam qualquer diagrama regular do enlace de quatro componentes a conter, antes de conhecermos a posição geométrica do eixo fixo (A)?

## Dados de entrada certificados

A ordem de componentes é ((L_1,L_2,L_3,A)), e a matriz integral de ligações da Etapa 366 é
[
\Lambda=
\begin{pmatrix}
0&0&0&1\\
0&0&0&1\\
0&0&0&1\\
1&1&1&0
\end{pmatrix}.
]
Em particular, (lk(A,L_i)=+1) para cada (i=1,2,3), nas orientações compatíveis já fixadas.

A Etapa 368 fixa os sinais dos seis cruzamentos do diagrama Borromeano de três componentes:
[
s(C_1),\ldots,s(C_6)=(-1,-1,-1,+1,+1,+1).
]
A ação cíclica é
[
L_1\mapsto L_2\mapsto L_3\mapsto L_1,qquad A\mapsto A,
]
e nos cruzamentos:
[
(C_1\ C_2\ C_3)(C_4\ C_5\ C_6).
]
A ação preserva os sinais e leva cada palavra de Gauss assinada à palavra da componente seguinte.

## Teorema — pelo menos seis cruzamentos mistos com o eixo

Considere qualquer diagrama regular orientado do enlace de quatro componentes que represente os números de ligação (lk(A,L_i)=+1).

Para cada par ((A,L_i)), a fórmula de ligação dá
[
2lk(A,L_i)=\sum_{x\in X(A,L_i)}s(x)=2,
]
onde (X(A,L_i)) é o conjunto dos cruzamentos mistos entre essas duas componentes e cada (s(x)\in\{-1,+1\}).

Como uma soma de (n) números de módulo um tem módulo no máximo (n), necessariamente
[
|X(A,L_i)|\geq 2.
]
Somando sobre os três pares distintos:
[
oxed{\sum_{i=1}^3|X(A,L_i)|\geq 6.}
]

A igualdade exige exatamente dois cruzamentos mistos entre (A) e cada (L_i), ambos positivos em cada par. A simetria cíclica também exige que os números de cruzamentos mistos dos três pares sejam iguais em um diagrama equivariante regular.

## O que foi acrescentado

1. A ação (C_3) foi verificada no código de Gauss assinado, não apenas na matriz de ligações.
2. O eixo (A) foi incorporado à ação como componente fixa no nível dos dados de componentes e ligações.
3. Obtivemos um limite inferior explícito para a complexidade de qualquer diagrama de quatro componentes: pelo menos seis cruzamentos mistos entre o eixo e o enlace Borromeano.

## Limitações

- O limite inferior não constrói um diagrama que o atinja.
- O código de Gauss assinado continua descrevendo apenas (L_1\cup L_2\cup L_3).
- Não foram determinados encontros por cima/baixo, sinais ou palavras de Gauss do eixo (A).
- A matriz de ligações e a simetria não determinam o tipo isotópico do enlace de quatro componentes.
- Não se afirma que seis seja o número mínimo de cruzamentos totais; é apenas o mínimo de cruzamentos mistos (A-L_i). Cruzamentos entre componentes (L_i) e auto-cruzamentos podem somar outros.

## Próxima etapa

Procurar uma projeção equivariante concreta do eixo fixo, ou recuperar sua posição como curva no complemento antes do preenchimento. A meta é construir os eventos mistos do eixo e verificar se existe um diagrama que realize o limite seis. Não escolher arbitrariamente uma posição para (A) apenas para obter o limite.

## Reprodutibilidade

- Script: `scripts/borromean_stage369_axis_crossing_lower_bound.py`
- Certificado: `certificados/borromean_stage369_axis_crossing_lower_bound.json`
- Workflow: `.github/workflows/borromean-stage369.yml`

**Classificação:** teorema elementar de limite inferior, verificado por script a partir de certificados prévios; existência de diagrama mínimo e tipo isotópico completo permanecem em aberto.

## Verificação CI

As execuções [49502607188](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49502607188) e [49502655030](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49502655030) terminaram com `success`. A segunda execução verificou novamente o certificado já versionado no branch `main`, sem diferenças. O script confirmou a equivariância das três palavras de Gauss assinadas e o limite inferior de seis cruzamentos mistos.
