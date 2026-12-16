# Etapa 583-CZ.3-AH.6 — censo conjunto global palavra–holonomia

**Data:** 16/12/2026  
**Estado:** execução CI em andamento; nenhum resultado global homologado.

## Objetivo

Calcular a tabela conjunta global entre as 30 classes de palavras binárias de comprimento oito sob D8 e as duas classes quadráticas de holonomia em F5*, somando os resultados de todos os joins reais do censo AG.

## Implementação

- Núcleo AH.4 otimizado por estados conjuntos assinatura×padrão e inclusão-exclusão exata por linha, coluna e par.
- Acumulação global em matriz 30×2 de decomposições brutas.
- Enumeração direta independente em até 64 joins pequenos elegíveis.
- Verificação de divisibilidade por quatro em cada uma das 60 células antes de normalizar para ciclos.
- Reconciliação das 30 marginais de palavra contra o histograma AG e das duas marginais de holonomia contra os totais AG.
- Verificação do total bruto de 629.743.355.272 decomposições e do total normalizado de 157.435.838.818 ciclos C8.
- O JSON publica tanto a matriz bruta de decomposições como a matriz normalizada de ciclos.

## Código e execução

- Código: `scripts/borromean_stage583cz3ah6_global_joint_census.cpp`.
- Workflow: `.github/workflows/verify-stage583cz3ah6-global.yml`.
- CI corrigido: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49788331941.
- Commits: código `852c56155b6d435b40cf5a5f1bfadc04f62daf52`; correção de contador/serialização `1d3ac00ee4c6c079e0149e32d8178e5b94df0193`; workflow `c2f5a903040b398f355d92ace3164c43f7633ef8`; correção do caminho de compilação `9073348be64e6430f668dad53ac8fed80aa06f03`.

## Critérios de homologação

Não homologar se qualquer célula não for divisível por quatro, se as marginais D8 ou de holonomia não coincidirem com AG, se o total bruto não for exatamente 629.743.355.272, se o total normalizado não for 157.435.838.818, ou se qualquer oráculo direto falhar.

## Limite interpretativo

A tabela descreve a associação entre palavra L/R e holonomia na matriz rotulada e na apresentação fixada. A palavra L/R continua dependente da apresentação e da rotulação; o resultado não estabelece invariância topológica nem causalidade.