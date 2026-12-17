# Etapa 583-CZ.3-AH.7.404 — dados abelianizados de transição entre árvores

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`  
**Base:** AH.386, AH.401, AH.402 e AH.403

## Pergunta

As cinco imagens dos geradores sobreviventes de cada apresentação associada a uma árvore geradora formam, ao menos na abelianização, uma base integral de `Z^5`?

## Método

Para cada uma das oito árvores, o verificador recupera os cinco geradores sobreviventes e suas palavras na base celular comum de `F_5`. Constrói a matriz de expoentes e calcula seu determinante exatamente pelo algoritmo fraction-free de Bareiss.

Para cada uma das 18 trocas elementares AH.402, registra os dados abelianizados dos lados de origem e destino. A propriedade testada é unimodularidade: determinante igual a +1 ou −1.

## Interpretação

A unimodularidade confirma que cada tupla induz uma base de `Z^5` após abelianização. Isso é uma condição necessária para que a tupla seja uma base livre de `F_5`, mas não é suficiente: automorfismos não triviais do grupo livre podem ter a mesma abelianização, e uma matriz unimodular não fornece por si só palavras inversas.

## Limite lógico

Esta etapa não constrói sequências de Nielsen, não calcula inversas não abelianizadas e não certifica as duas composições identidade entre as apresentações de árvores adjacentes. O objetivo é fornecer uma camada algébrica exata e barata para localizar possíveis obstruções antes da etapa não abeliana.

## Arquivos

- `scripts/verify_stage583cz3ah7_404_abelianized_tree_transitions.py`
- `scripts/tests/test_stage583cz3ah7_404_abelianized_tree_transitions.py`
- `.github/workflows/verify-stage583cz3ah7-404.yml`

## CI

**Status:** aguardando execução. AH.401–AH.403 não são declaradas homologadas por esta etapa.
