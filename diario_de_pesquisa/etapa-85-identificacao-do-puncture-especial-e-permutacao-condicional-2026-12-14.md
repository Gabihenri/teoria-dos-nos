# Etapa 85 — Identificação do puncture especial e permutação condicional — 14/12/2026

## 1. Identificação visual do puncture distinguido

A Figura 13(a) de Kotelskiy–Watson–Zibrowius (KWZ24), página impressa 1498, representa o tangle pretzel usado para explicar a identificação
\[
S^2_{4,*}\cong \partial B^3\setminus\partial T.
\]
O endpoint marcado com uma estrela está no canto superior esquerdo do diagrama. A Remark 5.3 (p. 1498) esclarece que, sobre \(\mathbb F\), o endpoint distinguido \(*\) só intervém na segunda etapa da construção dos invariantes Khovanov/Bar-Natan.

Na Figura 9 de Zibrowius, *On symmetries of peculiar modules, or δ-graded link Floer homology is mutation invariant*, os quatro punctures são numerados: 1 no alto à esquerda, 4 no alto à direita, 2 embaixo à esquerda e 3 embaixo à direita. Portanto, sob a identificação visual padrão entre as duas figuras, o puncture especial de KWZ24 corresponde ao puncture 1 de Zibrowius:
\[
*\leftrightarrow 1.
\]

Fontes:
- KWZ24, Figura 13 e Remark 5.3, p. 1498: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf/thin-links-and-conway-spheres.pdf
- Zibrowius, Figura 9: https://arxiv.org/pdf/1909.04267

## 2. Modelo coordenado compatível com a figura

Adote provisoriamente o quadrado com coordenadas no toro \(\mathbb R^2/\mathbb Z^2\), colocando os pontos de 2-torção nos quatro vértices modulo 1:
\[
1=(0,0),\quad
2=(0,\tfrac12),\quad
3=(\tfrac12,\tfrac12),\quad
4=(\tfrac12,0).
\]
A escolha coloca o puncture especial 1 na origem e faz os arcos 1–2, 2–3, 3–4 e 4–1 corresponderem, respectivamente, a lados verticais, horizontais, verticais e horizontais do quadrado.

Esta é uma marcação coordenada coerente com a disposição da Figura 9, mas a orientação geométrica dos eixos e a identificação exata dos lados com os ciclos fundamentais ainda precisam ser confrontadas com o levantamento da Figura 13(d).

## 3. Ação da rotação de quarto de volta no modelo

Considere
\[
J(x,y)=(-y,x).
\]
Então, módulo \(\mathbb Z^2\):
\[
J(1)=1,\qquad J(2)=4,\qquad
J(3)=3,\qquad J(4)=2.
\]
Logo, a permutação dos quatro punctures é
\[
(2\;4),
\]
com 1 e 3 fixos.

A rotação no sentido oposto é \(J^{-1}=-J\). Como \(-I\) é a transformação de deck do recobrimento duplo e desce trivialmente à esfera, \(J\) e \(J^{-1}\) induzem a mesma classe no grupo de mapeamentos da esfera apontada. Ambas induzem a ação de slope
\[
s\longmapsto -1/s.
\]

## 4. Limite lógico essencial

O cálculo acima é rigoroso para o modelo toroidal e para a identificação coordenada declarada. Ele não prova ainda que a rotação de \(\pi/2\) usada em KWZ24 §7.8 seja essa transformação específica da esfera apontada.

Para essa identificação geométrica faltam:
1. confirmar na Figura 13(d) quais direções dos arcos parametrizadores levantam aos eixos coordenados;
2. identificar a posição do eixo/centro da rotação no tangle efetivamente usado em §7.8;
3. verificar que a rotação preserva o endpoint distinguido \(*\) e realiza a permutação \((2\;4)\) sob a marcação transportada.

Se a rotação concreta não fixar o puncture especial, ela não pertence ao subgrupo apontado \(\operatorname{Mod}(S^2_{4,*})\) nesta marcação, e não pode ser representada diretamente por uma matriz de \(PSL(2,\mathbb Z)\) que fixa esse puncture.

## 5. Consequência para a investigação de T_b

Temos agora uma correspondência visual para o puncture especial, não apenas uma escolha de origem abstrata. O próximo teste deve ser geométrico: comparar a rotação descrita em KWZ24 §7.8 com a disposição dos quatro endpoints e com os arcos da Figura 13. Só depois disso devemos atribuir a matriz \(J\) à operação que constrói \(T_b\).

A matriz condicional da Etapa 80 continua sem validação. O dado de slope não foi usado para escolher a matriz.

## 6. Classificação

- **Fato visual/documental:** o endpoint marcado por estrela na Figura 13(a) é o superior esquerdo; o puncture 1 de Zibrowius também é o superior esquerdo.
- **Identificação sob a correspondência padrão das figuras:** \(*\leftrightarrow1\).
- **Cálculo condicional demonstrado:** no quadrado toroidal indicado, o quarto de volta fixa 1 e 3, troca 2 e 4, e age nos slopes por \(s\mapsto-1/s\).
- **Não determinado:** se a rotação concreta de KWZ24 §7.8 preserva o puncture especial e corresponde a esse quarto de volta na marcação escolhida.

Nenhuma alegação de novidade.
