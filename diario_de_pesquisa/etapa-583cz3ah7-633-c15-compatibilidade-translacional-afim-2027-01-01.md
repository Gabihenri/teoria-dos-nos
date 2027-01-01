# AH.7.633-C15 — compatibilidade translacional da conjugação afim no toro

**Data:** 01/01/2027  
**Estado:** implementação registrada; aguardando CI.

## Questão

Entre as transformações que preservam a rede de translações e comutam com a parte linear H, quais preservam também a transformação afim completa (x\mapsto Hx+a/2\) no toro (\mathbb R^4/\mathbb Z^4\)?

## Critério

Para (A\in GL(4,\mathbb Z)) com (AH=HA), a conjugação linear da aplicação afim produz a parte translacional (Aa/2). A transformação afim é preservada no toro se, e somente se, (Aa-a\in 2\mathbb Z^4). O critério é aplicado às matrizes e vetores a dos três modelos finitos.

## Método

O verificador retoma as sete matrizes racionais de AH.631 e filtra sucessivamente: (i) preservação da rede por (A\in GL(4,\mathbb Z)); (ii) comutação com H; (iii) congruência translacional (Aa\equiv a\pmod 2). Para os mapas que passam os três filtros, compara exatamente as assinaturas rotuladas dos grafos de candidatos.

## Limites

A auditoria é restrita às sete matrizes explícitas e aos dados afins dos modelos M1–M3. Não classifica o grupo completo de automorfismos afins, não procura conjugadores entre modelos diferentes e não substitui a análise das colagens e dos links topológicos do quociente.

## Classificação

**Critério algébrico:** (A\in GL(4,\mathbb Z)), (AH=HA) e (Aa-a\in2\mathbb Z^4) são condições necessárias e suficientes para que esse A preserve a aplicação afim especificada por (H,a/2) no toro.
**Em verificação computacional:** aplicação do critério à família finita de sete matrizes e comparação dos grafos nos casos elegíveis.
**Em aberto:** classificação global dos automorfismos afins e sua ação sobre toda a estrutura celular/topológica.
