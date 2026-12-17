# Etapa 583-CZ.3-AH.7.481 — função geradora recíproca das variações

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Motivação

A AH.479 estabeleceu uma involução sem pontos fixos que inverte o sinal da variação. A AH.480 homologou o cancelamento dos momentos ímpares. Esta etapa codifica todo o histograma em uma função geradora de Laurent e audita sua reciprocidade.

## Teorema

Para (P(z)=\sum_x z^{\Delta(x)}=\sum_d H(d)z^d), a involução implica (H(d)=H(-d)) e, portanto,
[
P(z)=P(z^{-1}).
]
Além disso, (P(1)) é o número total de trocas direcionadas. Os momentos são obtidos por potências do operador (z\,d/dz), avaliadas em (z=1).

## Coeficientes esperados a partir do artefato AH.478 homologado

Suporte ([-8,8]), coeficiente constante 112.552 e coeficientes positivos:
- (d=1): 84.512
- (d=2): 94.504
- (d=3): 91.136
- (d=4): 50.960
- (d=5): 24.848
- (d=6): 10.272
- (d=7): 1.408
- (d=8): 432

Os coeficientes negativos devem coincidir com os positivos correspondentes. (P(1)=828.696).

Momentos pares esperados: (M_2=6.371.488), (M_4=112.033.888), (M_6=2.855.399.008), (M_8=92.571.596.128). Os momentos ímpares até ordem 7 são nulos conforme AH.480.

## Artefatos

- Lema: `fundamentals/lemma-reciprocidade-funcao-geradora-variacoes.md`
- Verificador: `scripts/verify_stage583cz3ah7_481_reciprocal_generating_function.py`
- Testes: `scripts/tests/test_stage583cz3ah7_481_reciprocal_generating_function.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-481.yml`

## Estado

Pendente de cálculo integral, artefato, testes e CI verde. Os coeficientes e momentos indicados são alvos extraídos do artefato homologado AH.478, a serem reproduzidos independentemente pelo novo verificador.


## Resultado e homologação

**Homologada** na CI `50117556608`: [execução](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50117556608). O cálculo integral, o artefato `ah481-reciprocal-generating-function` e os testes unitários passaram.

O artefato confirmou (P(1)=828.696), suporte ([-8,8]), coeficientes recíprocos e a identidade (P(z)=P(z^{-1})). Os momentos ímpares de ordens 1, 3, 5 e 7 são nulos; os momentos pares são (M_2=6.371.488), (M_4=112.033.888), (M_6=2.855.399.008) e (M_8=92.571.596.128).
