# Etapa 583-CZ.3-AH.6 — censo conjunto global palavra–holonomia

**Data:** 16/12/2026  
**Estado:** homologada; CI concluída com sucesso.

## Objetivo

Calcular a tabela conjunta global entre as 30 classes de palavras binárias de comprimento oito sob D8 e as duas classes quadráticas de holonomia em F5*, somando os resultados de todos os joins reais do censo AG.

## Implementação e verificações

- Núcleo AH.4 otimizado por estados conjuntos assinatura×padrão e inclusão-exclusão exata por linha, coluna e par.
- Acumulação global em matriz 30×2 de decomposições brutas e matriz normalizada de ciclos.
- Enumeração direta independente em 64 joins pequenos elegíveis.
- Divisibilidade por quatro verificada em cada uma das 60 células; igualdade exata entre matriz bruta/4 e matriz normalizada.
- Reconciliação das 30 marginais de palavra contra o histograma AG e das duas marginais de holonomia contra os totais AG.
- 747.421.394 joins candidatos processados; 10.000 verificações diretas independentes registradas no baseline/oráculo; 64 comparações diretas célula a célula 30×2.
- Totais reproduzidos: 629.743.355.272 decomposições e 157.435.838.818 ciclos C8.

## Resultado homologado

- CI: [workflow 49788331941](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49788331941), job `ah6_global-global-joint-census`, conclusão `success`.
- Artefato: `borromean-stage583cz3ah6-global-joint-kernel-benchmark`, ID `16997193039`.
- SHA-256 do ZIP do artefato: `b5de961e89299bde4085d632793c2d4319cc885002f8ed3d0ef4f3402827006c`.
- SHA-256 do JSON interno: `53d6908fbbe200ec9f9cc4db8bc933a6ccd47e1d8153fd9eb1c7c3af14ce92a1`.
- Ciclos de holonomia quadrática `{1,4}`: **98.306.121.241**.
- Ciclos de holonomia não quadrática `{2,3}`: **59.129.717.577**.
- Diferença entre classes: **39.176.403.664** ciclos.
- Tempo total registrado: **2.596.197 ms**; pico RSS: **1.156.124 KiB**.
- O artefato contém a tabela conjunta global 30×2, o histograma de palavras D8 e estatísticas de concentração por componente.

## Concentração por componente

O censo abrange 35.294 componentes; 14.385 não contribuem com C8. Os quatro maiores concentram 40,60% do total; os dez maiores, 43,64%. O componente líder contribui com 12,16%. O resumo de concentração e a distribuição completa por C8/componente constam do JSON homologado.

**Limite de granularidade:** o artefato AH.6 não contém matrizes conjuntas 30×2 separadas por componente (`joint_by_component_cycles`). Portanto, concentração de C8 total por componente está disponível, mas a decomposição da informação mútua por componente e leave-one-component-out ainda não pode ser calculada.

## Limite interpretativo

A tabela descreve a associação entre palavra L/R e holonomia na matriz rotulada e na apresentação fixada. A palavra L/R continua dependente da apresentação e da rotulação; o resultado não estabelece invariância topológica, causalidade ou propriedade intrínseca do enlace de Borromeu.
