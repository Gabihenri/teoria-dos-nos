# AH.7.774-C15 — cohomologia do módulo residual completo

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53129547762`; job `verify`, etapa `Verify full residual module cohomology hypotheses`, sucesso).

A decomposição residual é \(R=L\oplus V\), com L trivial
unidimensional e V natural bidimensional. Pela AH.773,
\(H^n(S_3,V)=0\) para todo n≥0.

Para o fator trivial L≅F2, escrevemos S3=C3⋊C2. Como 3 é
invertível em F2, a cohomologia positiva de C3 com coeficientes
triviais em F2 se anula, e a sequência espectral de LHS reduz
\[
H^n(S_3,F_2)\cong H^n(C_2,F_2)\cong F_2
\]
para todo n≥0. Portanto
\[
H^n(S_3,R)\cong F_2\quad(n\ge0),
\]
em particular H1 e H2 são unidimensionais. Toda a cohomologia
não nula vem da reta trivial; o plano natural não contribui.

O verificador confirma a decomposição como soma direta, a ação
trivial na reta e a ação sem vetores fixos de C3 no plano. A
identificação cohomológica usa a decomposição de módulos e LHS,
não uma enumeração explícita de cociclos.

Este cálculo é do módulo residual R, não da ação de S4 sobre
o núcleo integral C0 nem da extensão original.

Verificador: `verificadores/ah7762_c15_residue_conjugation_action.py`.
