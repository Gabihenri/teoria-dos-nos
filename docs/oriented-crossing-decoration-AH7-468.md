# AH.7.468 — decoração orientada dos cruzamentos

## Objetivo
Estender o mapa combinatório planar com os dados locais de um diagrama de nó: quais ramos passam por cima/baixo, orientação das duas passagens e sinal do cruzamento.

## Convenção local explícita
Em cada vértice de cruzamento, os quatro darts aparecem na ordem cíclica positiva (anti-horária) (d_0,d_1,d_2,d_3). As duas passagens são os pares opostos ({d_0,d_2}) e ({d_1,d_3}). Uma passagem é marcada como over e a outra como under.

Para cada passagem, registra-se o dart de saída, isto é, o ramo cuja orientação aponta para fora do vértice. O outro dart do par é o ramo de entrada. O sinal local é definido por:
- (+1) se a direção tangente da passagem under está um quarto de volta anti-horário da direção tangente da passagem over;
- (-1) se está um quarto de volta horário.

Equivalentemente, se (i_o,i_u) são as posições cíclicas dos darts de saída over e under, respectivamente, o sinal é (+1) quando ((i_u-i_o)\bmod 4=1), e (-1) quando vale 3.

Esta é a convenção AH.7.468, fixada de modo operacional. A literatura usa convenções de sinal equivalentes após fixar orientação do plano, orientação das componentes e regra da mão direita; a convenção deve sempre ser declarada ao comparar códigos e invariantes. Ver KnotInfo, "Notation for knots" e Bar-Natan & van der Veen, *A Dozen Theory Questions*.

## Dados e validação
Cada registro contém identificador do cruzamento, ciclo de quatro darts, par over, par under, dart de saída de cada passagem e sinal declarado. O verificador exige:
1. quatro darts distintos e exatamente na ordem cíclica indicada;
2. pares over/under disjuntos, opostos e cobrindo os quatro darts;
3. exatamente um dart de saída em cada passagem;
4. sinal declarado igual ao sinal calculado pela convenção AH.7.468;
5. identificadores de cruzamento únicos.

## Alcance
O verificador certifica coerência interna da decoração local fornecida. Não identifica os quatro darts a partir de raster, não valida que os pares opostos representam os fios geométricos de um diagrama específico, nem prova isotopia. Não codifica ainda a correspondência de arcos entre cruzamentos, componentes ou movimentos Reidemeister. Fixtures sintéticas apenas.
