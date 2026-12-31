# Etapa 583-CZ.3-AH.7.512-C15 — quadrados das classes adicionais de grau um

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7512_c15_extra_h1_squares.py\`

## 1. Identificação estrutural

Considere a redução integral
\[
r_i:H^1(M_i;\mathbb Z)\otimes\mathbb F_2
\longrightarrow H^1(M_i;\mathbb F_2).
\]
Como \(H^1(M_i;\mathbb Z)\cong\mathbb Z^2\), a imagem tem dimensão dois. Pelos resultados AH.473 e AH.508, \(Sq^1\) tem núcleo de dimensão dois em \(H^1(M_i;\mathbb F_2)\), e esse núcleo coincide com \(\operatorname{im}r_i\).

Para qualquer \(u\in H^1(M_i;\mathbb F_2)\), vale a identidade instável
\[
Sq^1(u)=u\smile u.
\]
Logo, o mapa de quadrados
\[
q_i:H^1(M_i;\mathbb F_2)/\operatorname{im}r_i
\longrightarrow H^2(M_i;\mathbb F_2),\qquad [u]\mapsto u^2
\]
é bem definido e linear sobre \(\mathbb F_2\), pois \(Sq^1\) é linear. Seu núcleo é zero, já que o núcleo de \(Sq^1\) em grau um é exatamente \(\operatorname{im}r_i\). Portanto \(q_i\) é injetivo.

## 2. Dimensões

| Modelo | \(\dim H^1(F_2)\) | imagem integral | quociente | posto do quadrado |
|---|---:|---:|---:|---:|
| M1 | 4 | 2 | 2 | 2 |
| M2 | 3 | 2 | 1 | 1 |
| M3 | 3 | 2 | 1 | 1 |

Assim, as classes adicionais que não levantam integralmente são detectadas por seus quadrados. M1 tem duas direções independentes de quadrados; M2 e M3 têm uma cada.

## 3. Limites

O resultado determina a injetividade do mapa de quadrados no quociente, mas não fornece representantes concretos numa base de cociclos nem calcula produtos \(u\smile v\) entre classes adicionais distintas. Em característica dois, a identidade de polarização
\[
(u+v)^2=u^2+v^2
\]
mostra que o quadrado não detecta esses produtos mistos; eles exigem avaliação adicional em ciclos bar de grau dois ou um complexo celular explícito.

**Demonstrado:** mapa de quadrados injetivo no quociente das classes não integrais; postos 2,1,1.

Verificador: \`verificadores/ah7512_c15_extra_h1_squares.py\`.
