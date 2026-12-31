# Etapa 583-CZ.3-AH.7.534-C15 — representantes canônicos e estabilizadores das órbitas

**Data:** 31/12/2026  
**Verificador:** `verificadores/ah7534_c15_canonical_orbit_representatives.py`  
**Workflow:** [AH.7.534-C15](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53057476112)

## 1. Objetivo

Tornar explícita a partição de AH.532 após a correção da lei de grupo em AH.533. Para cada órbita, escolhemos o menor vetor lexicográfico na ordem de parâmetros
\[
(c_{12},c_{13},c_{14},c_{23},c_{24},c_{34},b_1,b_2,b_3,b_4,q).
\]
O verificador também calcula o estabilizador de cada representante sob as 16 mudanças possíveis dos levantamentos das translações.

## 2. Resultados

| Modelo | Representantes canônicos | Tamanho de cada órbita | Estabilizador de cada representante |
|---|---:|---:|---:|
| M1 | 64 | 2 | 8 |
| M2 | 16 | 4 | 4 |
| M3 | 16 | 4 | 4 |

Em todos os casos, verificou-se a identidade órbita-estabilizador:
\[
|\mathcal O(p)|\,|\operatorname{Stab}(p)|=16.
\]
Cada representante é uma tupla válida da auditoria corrigida; cada órbita está contida no conjunto de tuplas válidas; a enumeração cobre todas as tuplas sem sobreposição.

Os vetores completos dos representantes são impressos pelo verificador, em ordem lexicográfica, e podem ser reproduzidos diretamente no CI.

## 3. Interpretação

A etapa fornece um conjunto canônico de parâmetros para continuar o estudo do ansatz. Não transforma as órbitas em classes de cohomologia: a ação usada é apenas a das mudanças de levantamento já formalizadas. Ainda não foi demonstrado que toda equivalência entre extensões centrais seja gerada por essa ação.

## 4. Próximo passo

Investigar a construção de cociclos bar para representantes canônicos. A construção precisa partir da lei de grupo corrigida e verificar a identidade de cociclo em todos os argumentos, não apenas em amostras finitas. Só depois será possível comparar classes por cobordismos e relacioná-las com a UCT.

A classe de Whitehead em C15 permanece não determinada.
