# AH.7.633-C15 — compatibilidade translacional da conjugação afim no toro

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente após CI aprovada `53075677998`.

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
**Verificado computacionalmente:** CI `53075677998` concluída com sucesso. Em cada modelo M1–M3, três matrizes preservaram a rede inteira; somente a identidade comutou com H e satisfez a congruência translacional. Resultado agregado: 9 casos de rede, 3 de holonomia linear, 3 de compatibilidade afim e 3 comparações exatas de grafos.
**Em aberto:** classificação global dos automorfismos afins e sua ação sobre toda a estrutura celular/topológica.


## Homologação

A execução automatizada `53075677998` terminou com sucesso no job `affine-translation` (`164353370867`). O log confirmou os mesmos resultados nos três modelos: `identity`, `reflection` e `coordinate transposition` preservam a rede; somente `identity` passa pelos filtros de holonomia linear e translação afim. A conclusão é restrita à família explícita de sete matrizes e aos dados de AH.583.
