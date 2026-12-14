# Etapa 79 — Rotação afim de quarto de volta e ação em slopes — 14/12/2026

## 1. Motivação documental

Em *Thin links and Conway spheres*, §7.8, os autores afirmam que T_b é obtido pela soma de duas cópias de T_4_1 após girar uma delas por pi/2. A seção não fornece, nessa frase, uma matriz de mudança de marcação nem a identificação explícita dos endpoints com a parametrização do recobrimento toroidal.

A Figura 1 do mesmo artigo descreve uma outra operação: a rotação de um tangle em torno do eixo vertical para obter a decomposição sT_2. Não se deve confundir automaticamente essa operação da Figura 1 com a rotação de pi/2 da construção de T_b em §7.8.

## 2. Parte linear no recobrimento toroidal

Na carta toroidal padrão, considere:
\[
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]
Com a convenção de slope s=p/q representado pelo vetor coluna (q,p), temos:
\[
J(q,p)^T=(-p,q)^T.
\]
Logo, em QP¹:
\[
\boxed{s\longmapsto -1/s.}
\]
A matriz inversa é J^{-1}=-J. Como matrizes que diferem por -I induzem a mesma transformação projetiva, os sentidos horário e anti-horário de um quarto de volta dão a mesma ação em slopes nesta carta.

Esta é uma derivação exata para a rotação linear J na carta padrão. Ainda não é uma identificação provada com a rotação tridimensional da construção de T_b.

## 3. Levantamentos afins e permutação dos quatro punctures

Os quatro pontos de ordem dois do toro são:
\[
P_0=(0,0),\ P_1=(1,0),\ P_2=(0,1),\ P_3=(1,1)
\]
em F_2². A redução de J módulo 2 é:
\[
\bar J(x,y)=(y,x).
\]
Assim, J fixa P0 e P3 e troca P1 e P2.

Agora consideramos os levantamentos afins:
\[
F_t(x)=Jx+t,\qquad t\in F_2^2.
\]
Como a parte linear é sempre J, todos induzem a mesma ação em H_1 do toro e, portanto, a mesma transformação de slopes. Entretanto, suas permutações dos quatro pontos de ordem dois variam com t.

Tabela:
- t=P0: P0 e P3 fixos; P1↔P2.
- t=P3: P0↔P3; P1 e P2 fixos.
- t=P1: ciclo P0→P1→P3→P2→P0.
- t=P2: ciclo P0→P2→P3→P1→P0.

Em particular, há dois levantamentos afins com a mesma parte linear J que induzem ciclos de comprimento quatro nos quatro punctures.

## 4. Consequência para a reconstrução da rotação

A permutação dos quatro endpoints, mesmo que venha a ser identificada como um ciclo de quatro elementos, não basta para determinar a translação afim t sem a marcação absoluta dos punctures. Contudo, se a geometria mostrar que a transformação é um quarto de volta no recobrimento toroidal padrão, a parte linear já fica determinada como J (em PSL(2,Z)), independentemente de t.

Isso melhora o problema: em vez de procurar simultaneamente uma matriz e uma permutação arbitrárias, devemos verificar se a rotação espacial usada em §7.8 se levanta a uma aplicação afim com parte linear J no recobrimento toroidal definido pela parametrização de KWZ/Zibrowius.

## 5. Limites e hipóteses

Ainda não demonstramos:
1. que o eixo e o plano da rotação espacial de T_4_1 em §7.8 correspondem aos eixos da carta toroidal;
2. que a identificação de fronteira após a rotação preserva a base de slopes adotada;
3. qual t∈F_2² representa a translação do levantamento;
4. que a ação efetiva na marcação kht++ é exatamente s↦−1/s.

Também não se deve inferir t apenas do emparelhamento dos endpoints: a identificação dos endpoints do retângulo com P_i ainda está pendente.

## 6. Relação com os slopes publicados

Se a identificação padrão for confirmada, a transformação candidata é:
\[
s\mapsto-1/s,
\]
que troca 0 e infinito, e envia 4 para -1/4 e 15/4 para -4/15.

Esses valores são previsões condicionais, não resultados sobre T_b. A Tabela 2 de KWZ24 fornece slopes de invariantes de T_b, mas não afirma que eles sejam imagens diretas dos slopes de T_4_1 sob essa rotação isolada. O tangle-sum e a escolha da marcação precisam ser tratados antes de comparar os conjuntos.

## 7. Fontes

- Kotelskiy, Watson, Zibrowius, *Thin links and Conway spheres*, §7.8, rotação de pi/2 na construção de T_b: https://doi.org/10.1112/S0010437X24007152
- Mesmo artigo, Figura 1, rotação em torno do eixo vertical, operação distinta: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf
- Zibrowius, *On symmetries of peculiar modules*, recobrimento toroidal e ação de SL(2,Z): https://arxiv.org/abs/1909.04267

## 8. Classificação

- **Demonstrado:** J age em slopes por s↦−1/s na convenção (q,p).
- **Demonstrado:** os quatro levantamentos afins F_t têm a mesma parte linear e permutações distintas dos pontos de ordem dois.
- **Demonstrado:** t=P1 ou P2 produz ciclo de quatro punctures.
- **Condicional:** se a rotação de §7.8 for o quarto de volta na carta toroidal padrão, sua ação de slopes será s↦−1/s.
- **Não determinado:** identificação geométrica da rotação de §7.8 com a carta toroidal.
- **Não determinado:** t e a correspondência com os endpoints kht++.
- **Não demonstrado:** qualquer consequência direta para os slopes de T_b após o tangle-sum.

Sem alegação de novidade; os cálculos são consequências elementares da ação linear/afim no toro.
