# AH.7.788-C15 — palavra explícita do gerador do núcleo amalgamado

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53132176981`; job `verify`, etapa `Verify explicit amalgam kernel word`, sucesso).

Fixamos representantes lexicograficamente mínimos para as seis
classes de S4/V4 e percorremos o ciclo único
\(e_5\to e_3\to e_2\to e_0\to e_1\to e_4\to e_5\).
As transições nos vértices alternam entre os fatores B e A e
produzem, respectivamente,
\[
b=(1\ 2)\in B\setminus V_4,\qquad
a=(2\ 3)\in A\setminus V_4.
\]
A palavra associada ao ciclo é
\[
\boxed{w=(ba)^3=(ba)(ba)(ba).}
\]
Em S4, \(a^2=b^2=1\), e \(ba=(1\ 2\ 3)\) tem ordem 3,
portanto \(w=1\). No produto amalgamado, a palavra é reduzida:
seus seis sílabos alternam entre A e B, e nenhum pertence a V4.
Pelo teorema da forma normal para produtos amalgamados, w não é
a identidade em \(A*_{V_4}B\).

Como AH.785 provou que o núcleo é infinito cíclico e AH.786–AH.787
identificaram seu gerador pelo ciclo único, w gera o núcleo,
até inversão e conjugação.

Este é o primeiro representante explícito da única relação
adicional que precisa ser anulada para colar as seções locais.
Ainda não se calculou sua imagem em E para a extensão integral:
isso exige escolher levantamentos concretos de a e b e avaliar
\((\widetilde b\widetilde a)^3\in C_0\).

Verificador: `verificadores/ah7788_c15_explicit_amalgam_kernel_word.py`.
