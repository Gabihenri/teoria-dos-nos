# Etapa 583-CZ.3-AH.7.496-C15 — cálculo em cadeias da diferencial \(d_2:E^2_{3,0}\to E^2_{1,1}\)

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7496_c15_chain_level_d2.py\`

## 1. Cociclo da extensão cristalográfica

Considere a seção normalizada \(s(1)=1\), \(s(h)=g\), para \(C_2=\{1,h\}\). O cociclo de fator da extensão é
\[
f(q,r)=s(q)s(r)s(qr)^{-1}\in L.
\]
Como \(g^2=T(a)\), temos \(f(h,h)=a\), e os demais valores normalizados são zero. A classe de \(f\) é precisamente a classe afim \([a]\in H^2(C_2;L)\).

## 2. Representante bar e cap-produto

Na resolução bar normalizada, o gerador de \(H_3(C_2;\mathbb Z)\cong\mathbb Z/2\) é representado pelo ciclo periódico correspondente a \([h|h|h]\). O diferencial \(d_2\) da sequência LHS homológica é o cap-produto com o cociclo de fator. A fórmula de cap no representante dá
\[
[h|h|h]\frown f=f(h,h)[h]=a[h].
\]
Como \(Ha=a\), \(a[h]\) é ciclo em \(C_1(C_2;L)\); sua classe é \([a]\in \ker(H-I)/\operatorname{im}(I+H)=H_1(C_2;L)\). Assim, a identificação condicional da AH.489 fica demonstrada:
\[
d_2([1])=[a].
\]

## 3. Não trivialidade e injetividade

Nas bases invariantes de AH.487, \(a=(1,0)\). Todas as primeiras coordenadas das colunas de \(I+H_i\), expressas nessas bases, são pares; logo \(a\notin\operatorname{im}(I+H_i)\). Em cada modelo, \(2a\) é uma coluna de \(I+H_i\). Portanto \([a]\) tem ordem exatamente dois. Como \(E^2_{3,0}\cong\mathbb Z/2\), \(d_2\) é injetiva.

Consequentemente:
\[
E^3_{3,0}=0,\qquad
E^3_{1,1}\cong
\begin{cases}
\mathbb Z/2,&M1,\\
0,&M2,M3.
\end{cases}
\]
A primeira identidade elimina a possível diferencial \(d_3:E^3_{3,0}\to E^3_{0,2}\).

## 4. Alcance

A derivação usa o cociclo de fator da extensão e a fórmula padrão de cap da sequência LHS; a verificação integral confirma que a classe resultante é não nula nos três quocientes. Isso resolve a ressalva de AH.489. A etapa não escolhe ainda a classe de extensão final em M1; essa reconstrução é tratada a partir da filtração \(H_2\).
