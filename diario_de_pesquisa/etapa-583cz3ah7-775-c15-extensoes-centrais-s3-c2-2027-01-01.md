# AH.7.775-C15 — extensões centrais de S3 por C2

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53129788297`; job `verify`, etapa `Verify central extensions of S3 by C2`, sucesso).

Da AH.774, a contribuição cohomológica do módulo residual completo
vem apenas da reta trivial. Em particular,
\[
H^2(S_3,\mathbb F_2)\cong H^2(C_2,\mathbb F_2)\cong\mathbb F_2.
\]
Há exatamente duas classes de equivalência de extensões centrais
com ação trivial: a classe nula e a classe não nula.

A classe nula é representada por \(C_2\times S_3\). A classe não
nula pode ser representada pelo pullback da extensão
\(C_2\hookrightarrow C_4\twoheadrightarrow C_2\) ao longo do
homomorfismo sinal \(S_3\to C_2\):
\[
E=\{(g,t)\in S_3\times C_4:t\bmod2=\operatorname{sgn}(g)\}.
\]
Tem ordem 12, núcleo central C2 e não admite seção: todo levantamento
de uma reflexão de S3 tem ordem quatro, enquanto a reflexão tem ordem
dois. Equivalentemente, \(E\cong C_3\rtimes C_4\), com o gerador
de C4 agindo por inversão em C3.

O argumento LHS identifica H2 com F2; o verificador constrói as duas
extensões representativas, testa as leis de grupo, o núcleo, a
centralidade, a projeção e a inexistência de seção para a classe
não trivial. Isso classifica extensões centrais de S3 por C2 com
ação trivial, não a extensão integral original de C15.

Verificador: `verificadores/ah7775_c15_central_extensions_s3_c2.py`.
