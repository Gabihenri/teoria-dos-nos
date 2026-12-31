# Etapa 583-CZ.3-AH.7.522-C15 — auditoria do pareamento cup em relação às dimensões UCT

**Data:** 31/12/2026  
**Verificador:** `verificadores/ah7522_c15_uct_pairing_rank_audit.py`  
**Workflow:** [AH.7.522-C15](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53055602140)

## 1. Objetivo

Auditar se as classes de cohomologia de grau um, por meio de seus produtos cup, separam as classes de homologia de grau dois já representadas pelos seis ciclos de comutadores e pelos ciclos bar da contribuição Tor. A comparação é feita com as dimensões de (H_2(M_i;\mathbb F_2)) determinadas pela UCT em AH.500.

## 2. Hipóteses e método

Usam-se os modelos afins (M_1,M_2,M_3), os caracteres explícitos de AH.514, os ciclos integrais de comutadores e os ciclos bar de AH.516. Para cada ciclo (C), forma-se a linha
[
(\langle\alpha_p\smile\alpha_q,C\rangle)_{p,q}
]
com todos os pares ordenados de caracteres da base de (H^1(M_i;\mathbb F_2)). O posto é calculado por eliminação gaussiana exata em \(\mathbb F_2\).

Há seis ciclos de comutadores em cada modelo, mais dois ciclos Tor em M1 e um em M2/M3. Portanto, as matrizes têm dimensões (8\times16), (7\times9) e (7\times9).

## 3. Resultados computacionais

| Modelo | Matriz | Posto | Dimensão UCT de (H_2(\ ;\mathbb F_2)) | Diferença |
|---|---:|---:|---:|---:|
| M1 | 8 × 16 | 5 | 6 | 1 |
| M2 | 7 × 9 | 2 | 4 | 2 |
| M3 | 7 × 9 | 2 | 4 | 2 |

A execução aprovada confirmou ainda a decomposição UCT:
- M1: imagem da redução integral de dimensão 4 e contribuição Tor de dimensão 2;
- M2 e M3: imagem da redução integral de dimensão 3 e contribuição Tor de dimensão 1.

## 4. Interpretação

O pareamento dos produtos de classes de (H^1) com os ciclos selecionados tem posto inferior à dimensão UCT em todos os modelos. Assim, os produtos (H^1\smile H^1), avaliados nesse conjunto, não separam todas as direções de (H_2(M_i;\mathbb F_2)).

A deficiência não deve ser interpretada automaticamente como uma classe não nula específica nem como prova de que os ciclos selecionados sejam linearmente independentes em homologia. O cálculo mede o posto da matriz de avaliações dos cociclos cup nos ciclos construídos. A identificação de uma base global exige completar os cociclos de grau dois e certificar as relações no complexo bar global.

## 5. Classificação

**Verificado computacionalmente:** dimensões das matrizes, postos 5, 2 e 2, diferenças 1, 2 e 2, e decomposição UCT usada na comparação.

**Demonstrado condicionalmente aos resultados UCT anteriores:** os produtos de classes de grau um não fornecem, por estas avaliações, um sistema de posto suficiente para separar todas as dimensões de (H_2).

**Em aberto:** cociclos globais adicionais de grau dois, base completa de (H_2(M_i;\mathbb F_2)), pareamento perfeito e determinação do anel cohomológico completo.

**Não alterado:** a classe/torção de Whitehead em C15 permanece não determinada. Esta etapa não a resolve.

## 6. Fontes e dependências

AH.500 (dimensões UCT), AH.514 (caracteres e cociclos de grau um), AH.516 (ciclos bar Tor), AH.517 (matriz conjunta de pareamento), AH.521 (detecção de (Sq^1) nos ciclos Tor).

## 7. Próximo passo

Construir cociclos de grau dois que não sejam gerados pelos produtos de classes de grau um, com avaliação independente no complexo bar normalizado. Antes de alegar geração, calcular cociclos, cobordos e dimensão do quociente de cohomologia de modo exato.
