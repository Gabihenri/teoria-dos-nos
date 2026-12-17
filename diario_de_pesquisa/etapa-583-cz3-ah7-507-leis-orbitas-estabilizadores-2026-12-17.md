# Etapa 583-CZ.3-AH.7.507 — leis dos tamanhos das órbitas

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo
Explicitar as leis dos tamanhos das órbitas usadas na AH.506, distinguindo os estabilizadores (S_3) e (C_2).

## Resultado matemático esperado
Pelo teorema órbita-estabilizador, órbitas sob (S_3) têm tamanho 1, 3 ou 6, conforme a tripla tenha três, exatamente duas ou nenhuma igualdade entre coordenadas. Sob (C_2), as órbitas têm tamanho 1 ou 2, conforme as duas coordenadas trocadas coincidam ou não.

## Verificação
A CI `50130366783` foi aprovada integralmente. Foram verificadas 256 triplas (64 por representante), cobrindo os quatro estabilizadores com ordens `[6,2,2,6]`. As leis previstas foram confirmadas em todos os casos. Artefato `17150932710`, SHA-256 `d293572dcc8f903edc5f44b18504a9154225b05602c67dbbf2aa6f09d7d154fe`.

## Escopo
Identidade de ação de grupos finitos aplicada à codificação auxiliar do censo. Não é invariante topológico.
