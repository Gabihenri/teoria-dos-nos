# Etapa 117 — Auditoria dos sinais dos cruzamentos nas palavras do atlas — 14/12/2026

## 1. Objetivo

Calcular, a partir da regra efetiva de \`Tangle::CobComplex\`, o sinal algébrico atribuído a cada cruzamento das palavras do atlas de \(T_{4_1}\) e \(T_b\). O objetivo é produzir um diagnóstico da apresentação combinatória antes de tentar decompor \(T_b\) como soma de dois fatores.

## 2. Regra do código

No commit \`a8be0afe9d8e80396449eeb891930b62f47a0cf8\` de \`cbz20/khtpp\`, em \`sources/modules/Tangles.cpp\`:
- para \(x_i\), sinal positivo se as orientações adjacentes são opostas; negativo se iguais;
- para \(y_i\), sinal positivo se as orientações adjacentes são iguais; negativo se opostas.

Depois de registrar o sinal, a propagação de orientações permuta as duas entradas adjacentes. Caps e cups seguem as regras já auditadas na Etapa 116.

## 3. Resultado para \(T_{4_1}\)

Palavra:
\[
r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0.
\]
A palavra contém 9 cruzamentos. A sequência de sinais calculada é:
\[
(+,+,+,+,+,+,+,+,+).
\]
Portanto:
\[
n_+=9,\quad n_-=0,\quad w_{\rm palavra}=n_+-n_-=9.
\]

## 4. Resultado para \(T_b\)

Palavra:
\[
l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2.
\]
A palavra contém 18 cruzamentos. A sequência por slice é:
\[
(+,+,+,+,+,+,+,+,+,+,-,-,+,+,+,+,-,-).
\]
Logo:
\[
n_+=14,\quad n_-=4,\quad w_{\rm palavra}=10.
\]

Os quatro sinais negativos ocorrem nos slices \(y_3,y_3,y_3,y_3\) que, em cada ocorrência, encontram orientações opostas.

## 5. Comparação e diagnóstico

| Dado | \(T_{4_1}\) | \(T_b\) |
|---|---:|---:|
| número de cruzamentos | 9 | 18 |
| positivos | 9 | 14 |
| negativos | 0 | 4 |
| soma dos sinais na palavra | 9 | 10 |

O número de cruzamentos de \(T_b\) é o dobro do número na palavra de \(T_{4_1}\), compatível em contagem bruta com uma descrição por dois fatores de nove cruzamentos. Entretanto, a distribuição dos sinais não é simplesmente a duplicação da distribuição de \(T_{4_1}\).

## 6. O que não se pode concluir

1. A soma algébrica dos sinais da palavra não foi usada aqui como invariante topológico do tangle. Ela depende do diagrama e pode mudar por movimentos de Reidemeister I.
2. O resultado não contradiz a afirmação de KWZ24 §7.8: a descrição geométrica da soma pode envolver isotopias, escolhas de projeção e uma identificação de fronteira ainda não reconstruída.
3. Não podemos concluir que \(T_b\) não seja soma de dois \(T_{4_1}\), nem que um fator seja mirror.
4. Também não podemos identificar a rotação de \(\pi/2\) a partir dos símbolos \(x/y\). Esses símbolos codificam slices de cruzamento no diagrama de Morse, não uma matriz modular da esfera marcada.

## 7. Próximo teste

Para transformar o diagnóstico em comparação geométrica, será necessário:
- reconstruir diagramas orientados a partir das palavras;
- marcar quais cruzamentos pertencem a cada lado da Conway sphere na decomposição de §7.8;
- transportar as orientações através da identificação dos quatro extremos;
- comparar os fatores após a rotação e eventuais isotopias, não apenas comparar as palavras como strings.

## 8. Classificação

- **Calculado a partir das regras do código:** sinais dos 9 cruzamentos de \(T_{4_1}\) e dos 18 de \(T_b\).
- **Observação combinatória:** \(T_b\) tem 14 sinais positivos e 4 negativos.
- **Não determinado:** writhe topológico relevante para a decomposição, fatorização geométrica, puncture especial e classe modular.
- **Sem alegação de novidade.**

## 9. Referências

- \`cbz20/khtpp\`, commit \`a8be0afe9d8e80396449eeb891930b62f47a0cf8\`, \`sources/modules/Tangles.cpp\`.
- Kotelskiy–Watson–Zibrowius, “Thin links and Conway spheres”, §7.8, para a afirmação da decomposição geométrica de \(T_b\).
