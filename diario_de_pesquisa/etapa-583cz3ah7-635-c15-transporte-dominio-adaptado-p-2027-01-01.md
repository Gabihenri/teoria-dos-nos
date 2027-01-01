# AH.7.635-C15 — transporte exato para o domínio fundamental adaptado por P

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente após CI `53076302690` (job `164355363236`, sucesso).

## Objetivo

Dar o primeiro passo rigoroso para comparar M2 e M3 sem confundir o cubo fundamental padrão com a geometria transportada pela conjugação unimodular P de AH.552. Em vez de comparar a enumeração de M2 no cubo padrão com a enumeração independente de M3 no mesmo cubo, transportar a família finita de M2 para o paralelepípedo P([0,1]^4).

## Método

O verificador recupera P e confirma exatamente det(P)=-1, P H_M2=H_M3 P e P a_M2=a_M3. Cada registro de extremidade e cada vetor de germe da enumeração finita de M2 é transportado por P. A inversa exata P^-1 confirma que os pontos transportados pertencem ao domínio P-adaptado. As assinaturas globais e por vértice dos pares de germes são comparadas antes e depois do transporte, e as classes de vértice são verificadas sob a aplicação induzida no toro.

## Interpretação

A operação constrói a imagem exata da família de segmentos de M2 no domínio fundamental transportado. A classificação de pares de germes deve ser preservada por invertibilidade linear: colinearidade e sinal de proporcionalidade são invariantes sob P.

## Limites

Este verificador não é uma enumeração independente de todos os segmentos de M3 recortados em P([0,1]^4). Ele apenas transporta a família de M2 e certifica suas assinaturas locais. Portanto, não estabelece que essa família coincida com uma enumeração geométrica independente no paralelepípedo, nem prova equivalência topológica global. Essa enumeração independente adaptada será uma etapa posterior.

## Classificação

**Demonstrado algebricamente:** P induz conjugação afim entre os modelos no toro.

**Verificado computacionalmente:** transporte exato de 1.086 segmentos e 2.172 germes; 96 classes de vértices transportadas bijetivamente; assinaturas preservadas (25.100 pares não colineares, 3.530 de raios opostos e 2.444 de mesmo raio), conforme CI `53076302690`.

**Em aberto:** enumeração independente de M3 dentro de P([0,1]^4), comparação de completude e análise dos dados de colagem.
