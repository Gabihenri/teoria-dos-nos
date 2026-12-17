# Etapa 583-CZ.3-AH.7.421 — seleção lexicográfica da árvore geradora

**Data:** 17/12/2026  
**Pré-requisitos:** AH.7.419 (enumeração exaustiva das árvores mínimas) e AH.7.420 (perfis dos ciclos fundamentais nas duas minimizadoras).

## Pergunta

É possível selecionar uma árvore geradora canônica entre as duas árvores de custo primário mínimo, usando um critério secundário que considere simultaneamente os onze ciclos fundamentais?

## Regra de seleção

Critério lexicográfico:
1. Minimizar a soma dos pesos das arestas da árvore (comprimento dos transportes Nielsen certificados).
2. Entre árvores com custo primário mínimo, minimizar a soma dos custos totais dos onze ciclos fundamentais, em que cada custo total é a soma da rota única na árvore e do transporte da corda.
3. Usar o maior custo individual de ciclo apenas como critério terciário, se necessário.

A comparação AH.420 mostra:
- Árvore com aresta 0–1: custo primário 15; soma dos ciclos 132; máximo individual 16.
- Árvore com aresta 2–3: custo primário 15; soma dos ciclos 124; máximo individual 16.

## Resultado esperado

A regra secundária seleciona unicamente a árvore com aresta 2–3, reduzindo a soma dos custos dos ciclos em 8 unidades. O critério terciário não desempata, pois o máximo individual é 16 em ambas.

## Limites

Esta é uma regra de seleção lexicográfica entre as duas árvores mínimas já certificadas no grafo finito de oito vértices e dezoito arestas. O segundo objetivo é um escore combinatório definido nesta pesquisa; não é invariante topológico nem prova de minimalidade global de palavras Nielsen em Aut(F5).

## Arquivos

- `scripts/verify_stage583cz3ah7_421_lexicographic_mst_selection.py`
- `scripts/tests/test_stage583cz3ah7_421_lexicographic_mst_selection.py`
- `.github/workflows/verify-stage583cz3ah7-421.yml`

Resultado aguardando CI.

## Resultado homologado

A CI **50072745659** concluiu com sucesso, com **2 testes aprovados** (19,02 s).

Resultado reproduzido pelo verificador:
- custo primário mínimo: **15**;
- número de minimizadores primários: **2**;
- árvore selecionada: `(0,2), (1,3), (2,3), (2,4), (2,7), (4,5), (6,7)`;
- a árvore contém a aresta **2–3** e não contém **0–1**;
- escore secundário: **124**, contra **132** da outra árvore;
- melhoria secundária: **8**;
- máximo individual dos ciclos: **16** em ambas;
- seleção única pelo segundo critério.

A regra lexicográfica seleciona, portanto, uma única árvore entre as duas minimizadoras do custo primário. O critério terciário (máximo individual) não participa do desempate, pois os valores são iguais.

CI: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50072745659
