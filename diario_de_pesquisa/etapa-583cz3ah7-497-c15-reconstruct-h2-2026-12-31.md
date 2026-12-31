# Etapa 583-CZ.3-AH.7.497-C15 — reconstrução de \(H_2\) a partir de \(E^\infty\)

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7497_c15_reconstruct_h2.py\`

## 1. Estabilização dos termos

AH.488 calcula
\[
E^3_{0,2}\cong
\begin{cases}
\mathbb Z^2\oplus(\mathbb Z/2)^2,&M1,\\
\mathbb Z^2\oplus\mathbb Z/2,&M2,M3.
\end{cases}
\]
AH.496 demonstra que \(d_2:E^2_{3,0}\to E^2_{1,1}\) é injetiva. Logo \(E^3_{3,0}=0\), e não há diferencial \(d_3\) entrando em \(E^3_{0,2}\). Não há fontes de diferenciais posteriores com índice vertical não negativo. Portanto \(E^\infty_{0,2}=E^3_{0,2}\).

Também:
\[
E^\infty_{1,1}\cong
\begin{cases}
\mathbb Z/2,&M1,\\
0,&M2,M3,
\end{cases}
\qquad E^\infty_{2,0}=H_2(C_2;\mathbb Z)=0.
\]

## 2. Filtração de \(H_2\)

A filtração espectral fornece:
\[
0\longrightarrow E^\infty_{0,2}
\longrightarrow H_2(M_i;\mathbb Z)
\longrightarrow E^\infty_{1,1}
\longrightarrow0.
\]
Para M2 e M3, o quociente é zero; portanto \(H_2=E^\infty_{0,2}\).

Para M1, resta uma extensão por \(\mathbb Z/2\). Pela dualidade integral de Poincaré e UCT,
\[
\operatorname{Tor}H_2(M_1;\mathbb Z)
\cong\operatorname{Tor}H_1(M_1;\mathbb Z)
\cong(\mathbb Z/2)^2.
\]
Como \(E^\infty_{0,2}\) já contém exatamente \((\mathbb Z/2)^2\), AH.492 implica que a classe da extensão tem projeção não nula na parte livre módulo dois. É, portanto, a órbita livre-acoplada. O grupo total preserva a torção e tem posto livre dois.

## 3. Resultado

\[
\boxed{H_2(M_1;\mathbb Z)\cong\mathbb Z^2\oplus(\mathbb Z/2)^2}
\]
\[
\boxed{H_2(M_2;\mathbb Z)\cong H_2(M_3;\mathbb Z)
\cong\mathbb Z^2\oplus\mathbb Z/2}
\]

**Demonstrado:** tipos abstratos dos grupos \(H_2\), usando diferenciais da sequência espectral, filtração, dualidade e UCT.

**Ainda não identificado:** a aplicação geométrica concreta \(E^\infty_{0,2}\to H_2\) e um cociclo preferido que represente a extensão de M1. O tipo abstrato da extensão de M1, porém, está determinado como livre-acoplado.
