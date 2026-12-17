# Etapa 583-CZ.3-AH.7.507 — leis dos tamanhos das órbitas

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo
Explicitar as leis dos tamanhos das órbitas usadas na AH.506, distinguindo os estabilizadores (S_3) e (C_2).

## Resultado matemático esperado
Pelo teorema órbita-estabilizador, órbitas sob (S_3) têm tamanho 1, 3 ou 6, conforme a tripla tenha três, exatamente duas ou nenhuma igualdade entre coordenadas. Sob (C_2), as órbitas têm tamanho 1 ou 2, conforme as duas coordenadas trocadas coincidam ou não.

## Verificação
O script testa as fórmulas em 256 pares (representante, tripla) de um domínio finito explícito. O estatuto final depende da execução da CI.

## Escopo
Identidade de ação de grupos finitos aplicada à codificação auxiliar do censo. Não é invariante topológico.
