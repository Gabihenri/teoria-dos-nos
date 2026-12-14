# Etapa 84 — Parametrização apontada e critério para a ação da rotação — 14/12/2026

## 1. Distinção confirmada em KWZ24

Na seção 5.1, KWZ24 afirma que a parametrização de (S^2_{4,*}) usada para (widetilde{Kh}) é dada pelos dois arcos pontilhados da Figura 13(c), enquanto a identificação de (S^2_{4,*}) com (partial B^3\setminus\partial T) usa a parametrização do tangle na Figura 13(a). A seção 5.1 também declara que a parametrização usada em Khovanov é diferente da parametrização de HFT: são dois arcos, e um puncture é distinguido.

Fontes:
- KWZ24, §5.1, linhas correspondentes à Figura 13 e à parametrização: https://doi.org/10.1112/S0010437X24007152
- PDF, Figura 13 e discussão: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf

## 2. O que significa ser apontado

A classe de curvas (widetilde{Kh}(T)) vive em (S^2_{4,*}), com um puncture especial (*). A ação de reparametrização relevante para as fórmulas de slopes é a ação do grupo de mapeamentos que fixa esse puncture, identificado com (PSL(2,mathbb Z)) via o duplo recobrimento ramificado (T^2\to S^2_{4,*}).

KWZ24 §5.3 define, para slope (p/q), a curva (r_n(p/q)) como imagem de (r_n(0)) por uma matriz
[
\begin{pmatrix}q&r\\p&s\end{pmatrix},\qquad qs-pr=1.
]
A transformação leva linhas de slope 0 a linhas de slope (p/q).

## 3. Cálculo condicional da rotação de quarto de volta no recobrimento

No modelo toroidal padrão, considere
[
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
]
Ela envia ((x,y)\mapsto(-y,x)). Para uma reta de slope (s=y/x), a imagem tem slope
[
s'=\frac{x}{-y}=-\frac1s,
]
com (0\leftrightarrow\infty).

O mapa (J) fixa a origem do toro e, portanto, se o puncture especial estiver representado pela origem, a transformação desce a uma classe de mapeamento que fixa (*). Modulo 2, (J) fixa ((0,0)) e ((1,1)), e permuta ((1,0)) com ((0,1)).

Atenção: (J^2=-I), e (-I) atua como transformação de deck do duplo recobrimento, trivial no quociente esférico. Assim, a classe induzida no quatro-punctured sphere tem ordem 2, embora (J) seja uma rotação de 90 graus no toro. Não devemos descrever sem qualificação essa classe como uma rotação esférica de ordem 4.

## 4. Confronto com Zibrowius

Zibrowius, *On symmetries of peculiar modules*, §4, Observation 4.2, identifica (SL(2,\mathbb Z)) agindo no recobrimento planar; as duas matrizes geradoras induzem half-twists na esfera. O texto afirma que, ao fixar um dos quatro punctures, as reparametrizações até homotopia correspondem a (PSL(2,\mathbb Z)). Ver:
https://ems.press/content/serial-article-files/32908

Isso confirma o quadro algébrico para uma esfera apontada, mas não identifica, por si só, a rotação geométrica particular da construção de (T_b).

## 5. Critério que falta para identificar a rotação de KWZ24

Para concluir que a rotação usada em KWZ24 §7.8 é representada por (J), precisamos verificar simultaneamente:

1. o puncture especial (*) é um dos pontos fixos da rotação no modelo de fronteira;
2. a identificação da Figura 13(a) com o modelo toroidal leva a base de slopes adotada à base ((x,y)) em que (J) foi escrito;
3. a orientação da rotação é a que corresponde a (J), e não a (J^{-1}), nem a uma conjugada (P J P^{-1});
4. a marcação dos outros três punctures e os arcos parametrizadores é compatível.

Sem esses dados, (s\mapsto-1/s) permanece uma ação condicional no chart padrão, não o mapa já demonstrado de (T_{4_1}\to T_b).

## 6. Consequência para a hipótese matricial da Etapa 80

A matriz condicional da Etapa 80,
[
A=\begin{pmatrix}0&1\\-1&4\end{pmatrix},
\qquad f(s)=4-\frac1s,
]
não pode ser promovida a matriz da rotação apenas porque combina dois pares de slopes observados. Ela difere de (J) por uma composição com shear, e esse shear teria de ser demonstrado geometricamente na marcação da fronteira.

Em particular, a comparação de slopes (infty,4,15/4) não substitui a identificação da classe de mapeamento.

## 7. Classificação

- **Fato textual confirmado:** Khovanov usa uma parametrização apontada, diferente da parametrização de HFT.
- **Fato textual confirmado:** (PSL(2,\mathbb Z)) descreve reparametrizações da esfera que fixam o puncture distinguido.
- **Cálculo demonstrado no chart padrão:** (J) age nos slopes por (s\mapsto-1/s).
- **Não determinado:** se a rotação concreta de KWZ24 §7.8 corresponde a (J), a (J^{-1}), ou a uma conjugada.
- **Não determinado:** qual puncture do tangle atlas é o puncture especial na marcação da Figura 13(a).

Nenhuma alegação de novidade.
