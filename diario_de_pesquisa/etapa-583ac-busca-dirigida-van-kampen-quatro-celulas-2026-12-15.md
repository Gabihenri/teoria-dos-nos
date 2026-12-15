# Etapa 583-AC — busca dirigida de Van Kampen em quatro células, raio 3

**Data:** 15/12/2026  
**Branch:** `main`  
**CI homologada:** [execução 49663113523](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49663113523), conclusão `success`.  
**Artefato:** `borromean-stage583ac-directed-vankampen-four-cells`, ID `16936283853`.

## Objetivo

Ampliar a busca da Etapa 583-AB de até três para até quatro células orientadas, mantendo o comprimento reduzido dos conjugadores limitado a 3. Os 45 alvos são reconstruídos novamente a partir dos cinco artefatos-fonte originais, pelo preparador auditado da Etapa 583-AB.

## Construção

Seja (C) o conjunto com a identidade e as 1.122 células orientadas distintas obtidas dos três relatores e seus inversos, conjugados por palavras reduzidas de comprimento no máximo 3.

Defina
[
D_2=\{\operatorname{red}(ab):a,b\in C\}.
]
Como a identidade pertence a (C), (D_2) inclui produtos de até duas células. Uma fatoração em até quatro células equivale a
[
w=pq,\qquad p,q\in D_2.
]

O teste percorre (p\in D_2), calcula (q=\operatorname{red}(p^{-1}w)) e consulta (q\in D_2) por igualdade exata de palavras reduzidas. O código guarda testemunhos e verifica o produto integral quando encontra uma solução. A poda de comprimento usa o número de cancelamentos entre o prefixo de (p) e o prefixo de (w); o controle positivo sintético da CI valida essa condição.

## Tamanho da busca

| Quantidade | Valor |
|---|---:|
| (|C|), incluindo identidade | 1.123 |
| Produtos ordenados brutos (C\times C) | 1.261.129 |
| Palavras distintas em (D_2) | 1.258.837 |
| Duplicatas eliminadas | 2.292 |
| Comprimento máximo de célula | 16 |
| Comprimento máximo em (D_2) | 32 |
| Varredura máxima por alvo | 1.258.837 |

O conjunto (D_2) foi materializado como tabela hash de palavras codificadas; (D_3) e (D_4) não foram materializados.

## Resultados nos 45 alvos

| Padrão de sinais | Alvos | Preenchidos em (D_2D_2) | Não preenchidos |
|---|---:|---:|---:|
| ((+1,-1,-1)) | 15 | 0 | 15 |
| ((-1,+1,-1)) | 15 | 0 | 15 |
| ((-1,-1,+1)) | 15 | 0 | 15 |
| **Total** | **45** | **0** | **45** |

As 45 palavras-alvo têm comprimento reduzido 26. A CI validou ainda 31 controles positivos sintéticos com testemunhos de quatro células e um controle negativo de comprimento 129, impossível porque quatro células têm comprimento total no máximo 64. Os controles passaram.

## Correção de implementação registrada

A primeira execução, `49662994949`, falhou no controle positivo com código de saída 6. A inspeção mostrou que a poda de prefixo comparava o sufixo de (p), quando a redução de (p^{-1}w) exige comparar o prefixo de (p) com o prefixo de (w). A condição foi corrigida e o teste positivo passou na execução subsequente `49663113523`.

A correção foi preservada no código e na CI; a primeira falha não foi descartada do histórico.

## Interpretação

Nenhuma das 45 terceiras imagens admite preenchimento em até quatro células com conjugadores de raio 3, isto é, nenhuma pertence ao conjunto finito (D_2D_2) testado.

Isso não prova não-pertença ao fecho normal completo. A busca continua limitada simultaneamente pelo número de células (quatro) e pelo raio dos conjugadores (três). Não se deve confundir esse resultado com a busca de seis células e raio 2 da Etapa 583-Y: os dois domínios são distintos e não estão ordenados por inclusão.

Também não há conclusão sobre preservação periférica, realização geométrica ou homeomorfismo do complemento de Borromeu.

## Reprodutibilidade

- Preparação dos 45 alvos e hashes das fontes: `scripts/borromean_stage583ab_prepare_finalize.py`.
- Busca exata: `scripts/borromean_stage583ac_directed_vankampen.cpp`.
- Validação e certificado: `scripts/borromean_stage583ac_finalize.py`.
- Workflow: `.github/workflows/borromean-stage583ac-directed-vankampen.yml`.
- Certificado JSON completo: artefato CI `16936283853`.

## Próximo passo

Antes de ampliar novamente o número de células, comparar o domínio já testado com a busca anterior de seis células e raio 2, ou desenvolver uma busca de cinco/seis células com raio 3 usando decomposições balanceadas, limites de comprimento e partição por prefixos. A próxima etapa deverá preservar os mesmos 45 alvos e controles independentes.
