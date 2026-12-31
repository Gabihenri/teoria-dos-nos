# Etapa 583-CZ.3-AH.7.504-C15 — produtos associativos com a classe \(z=x_1\smile x_2\)

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7504_c15_h1_cup_z_vanish.py\`

## 1. Classe considerada

Em cada modelo, seja \(z=x_1\smile x_2\in H^2(M_i;\mathbb Z)\), a classe cujo componente livre e torsional foi determinado em AH.502.

AH.472 demonstrou \(x_1^2=x_2^2=0\). Pela associatividade:
\[
x_1\smile z=x_1\smile(x_1\smile x_2)
=(x_1^2)\smile x_2=0.
\]
Analogamente, pela anticomutatividade:
\[
x_2\smile z=x_2\smile x_1\smile x_2
=-x_1\smile x_2\smile x_2
=-x_1\smile(x_2^2)=0.
\]

## 2. Resultado

Nos três modelos:
\[
\boxed{x_1\smile z=x_2\smile z=0\in H^3(M_i;\mathbb Z).}
\]

A conclusão independe da componente torsional de \(z\); vale também em M1, onde essa componente é não nula.

## 3. Limite

Isso determina \(H^1\smile z\), mas não o produto com o outro gerador livre de \(H^2\), nem com os geradores torsionais independentes. Esses produtos exigem representantes adicionais de \(H^2\).

**Demonstrado:** anulação dos dois produtos \(H^1\times\langle z\rangle\to H^3\).

**Em aberto:** produtos com o complemento de \(z\) em \(H^2\).
