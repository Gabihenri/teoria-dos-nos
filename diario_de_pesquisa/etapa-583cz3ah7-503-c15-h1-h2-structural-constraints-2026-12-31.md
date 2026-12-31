# Etapa 583-CZ.3-AH.7.503-C15 — restrições estruturais para o produto \(H^1\times H^2\to H^3\)

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7503_c15_h1_h2_structural_constraints.py\`

## 1. Dados aditivos já estabelecidos

Nos três modelos:
\[
H^1\cong\mathbb Z^2,\quad
H^2\cong\mathbb Z^2\oplus T_i,\quad
H^3\cong\mathbb Z^2\oplus T_i,
\]
com \(T_1=(\mathbb Z/2)^2\) e \(T_2=T_3=\mathbb Z/2\).

## 2. Restrições universais

Pela bilinearidade do produto cup, para \(\alpha\in H^1\) e \(\tau\in\operatorname{Tor}H^2\), se \(2\tau=0\), então
\[
2(\alpha\smile\tau)=\alpha\smile(2\tau)=0.
\]
Logo
\[
H^1\times\operatorname{Tor}H^2\longrightarrow
\operatorname{Tor}H^3
\]
é um mapa bilinear de expoente divisor de dois. Como os grupos torsionais de \(H^2\) e \(H^3\) têm os mesmos tipos abstratos, as matrizes possíveis são sobre \(\mathbb F_2\): 2×2 em M1 e 1×1 em M2/M3, para cada gerador de \(H^1\).

Para a parte livre, o produto induz um mapa
\[
H^1_{\mathrm{free}}\otimes H^2_{\mathrm{free}}
\longrightarrow H^3_{\mathrm{free}},
\]
representado por dois blocos inteiros 2×2, um para cada gerador de \(H^1\). Também pode haver componentes torsionais quando o segundo argumento é livre.

## 3. Limite lógico

Os grupos aditivos e o mapa \(H^1\times H^1\to H^2\) não determinam esses blocos. A classificação exige representantes de cociclos de grau dois e avaliação do cup em cadeias de grau três, ou um complexo celular integral explícito do quociente afim.

**Demonstrado:** tipos dos grupos, destino dos produtos com torsão e restrições de expoente.

**Em aberto:** todas as matrizes numéricas do mapa \(H^1\times H^2\to H^3\). Nenhuma matriz é postulada sem cálculo de cadeias.
