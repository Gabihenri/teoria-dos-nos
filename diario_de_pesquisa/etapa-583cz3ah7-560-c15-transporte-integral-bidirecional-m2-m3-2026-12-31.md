# AH.7.560-C15 — transporte integral bidirecional M2–M3

**Data:** 31/12/2026

## Objetivo

Separar e auditar a parte puramente integral da equivalência M2–M3, independentemente dos parâmetros centrais e das escolhas de seção.

## Verificações

O verificador `verificadores/ah7560_c15_bidirectional_integral_transport.py` confirma exatamente:

1. \(\det P=-1\), logo \(P\in GL(4,\mathbb Z)\);
2. \(P^{-1}P=PP^{-1}=I\), com ambas as matrizes integrais;
3. \(PH_{M2}=H_{M3}P\) e \(Pa_{M2}=a_{M3}\), incluindo as identidades inversas;
4. a base integral corrigida de M3 é exatamente \(B_3=PB_2\);
5. \((I+H_{M3})B_3=0\).

## Escopo

A etapa certifica a equivalência bidirecional dos pares integrais distinguidos e o transporte do reticulado-kernel. Não valida, por si só, a naturalidade da mudança de seção nem classifica extensões centrais. Essas questões continuam dependentes das etapas AH.553–559.

## Homologação

A homologação depende da CI AH.560. A cadeia integrada AH.559 continua sendo o teste decisivo das identidades de transporte dos parâmetros centrais.
