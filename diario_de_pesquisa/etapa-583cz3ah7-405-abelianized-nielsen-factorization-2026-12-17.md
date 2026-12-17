# Etapa 583-CZ.3-AH.7.405 — fatoração elementar das transições abelianizadas

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`  
**Base:** AH.401, AH.402 e AH.404

## Pergunta

As matrizes relativas entre as bases abelianizadas associadas a árvores adjacentes podem ser decompostas em operações elementares integrais?

## Construção

Para cada transição orientada da AH.402, sejam (M_s) e (M_t) as matrizes cujas linhas são as imagens abelianizadas das bases sobreviventes de origem e destino na base celular comum. Calculamos exatamente
[
U_{s,t}=M_t M_s^{-1}.
]
Como ambas as matrizes são unimodulares, (U_{s,t}) também deve ser unimodular.

O verificador reduz cada (U_{s,t}) à identidade por operações elementares de linha: permutações, mudanças de sinal e adição de múltiplos inteiros de uma linha a outra. A sequência registrada é reaplicada à matriz original para certificar a fatoração.

## Resultado computacional esperado

O script verifica as 18 transições orientadas e registra as matrizes relativas e as sequências elementares completas. A CI deve confirmar o resultado executando o verificador e os testes.

## Limite lógico

As operações elementares são fatorações em (mathrm{GL}(5,mathbb Z)), isto é, no nível da abelianização. Elas são sombras candidatas de movimentos de Nielsen, mas ainda não foram levantadas a substituições de palavras em (F_5). Uma mesma matriz abelianizada pode corresponder a diferentes automorfismos não abelianos. Portanto, esta etapa não prova equivalência de Nielsen nem fornece inversas de palavras.

## Arquivos

- `scripts/verify_stage583cz3ah7_405_abelianized_nielsen_factorization.py`
- `scripts/tests/test_stage583cz3ah7_405_abelianized_nielsen_factorization.py`
- `.github/workflows/verify-stage583cz3ah7-405.yml`

## CI

**Status:** aguardando execução; não declarar homologação antes do resultado do workflow.
