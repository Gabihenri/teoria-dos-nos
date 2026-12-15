# Etapa 349 — Cohomologia em característica 3 da abelianização — 15/12/2026

## Objetivo

Testar se a primeira redução finita da abelianização,
\[
M=K_{\mathrm{ab}}/3K_{\mathrm{ab}}\cong(\mathbb F_3)^6,
\]
detecta cociclos não triviais para a ação de \(C_3\).

A característica 3 é o caso relevante que não é coberto pelo argumento de média por \(|C_3|^{-1}\).

## Cálculo

Seja \(F\in GL_6(\mathbb F_3)\) a matriz da ação induzida, obtida do certificado integral da Etapa 347. Defina
\[
D=F-I,\qquad N=I+F+F^2.
\]
Em característica 3,
\[
N=(F-I)^2=D^2,
\]
e \(ND=0\), pois \(F^3=I\).

A eliminação gaussiana exata sobre \(\mathbb F_3\) fornece
\[
\operatorname{rank}(D)=4,\qquad
\operatorname{rank}(N)=2.
\]
Como \(\operatorname{im}D\subseteq\ker N\) e
\[
\dim\operatorname{im}D+\dim\ker N=4+(6-2)=8
\]
(atenção: a dimensão do núcleo é 4), os dois espaços coincidem:
\[
\operatorname{im}(F-I)=\ker(I+F+F^2).
\]
Logo
\[
\boxed{H^1(C_3,K_{\mathrm{ab}}/3K_{\mathrm{ab}})=0.}
\]

A soma correta de dimensões é \(\dim\operatorname{im}D=4=\dim\ker N\); a cohomologia tem dimensão \(6-2-4=0\).

## Interpretação

A primeira abelianização não detecta classes não triviais nem integralmente (Etapa 347), nem após redução módulo 3. Para primos \(p\ne3\), a cohomologia positiva de \(C_3\) em qualquer \(\mathbb F_p[C_3]\)-módulo é nula pelo argumento de média. Portanto, a abelianização finita \(K_{\mathrm{ab}}/pK_{\mathrm{ab}}\) não detecta classes para nenhum primo.

Isso não exclui classes não abelianas em quocientes finitos de \(K\). Tampouco permite inferir que \(H^1(C_3,K)\) seja trivial.

## Certificação

- Script: \texttt{scripts/borromean_stage349_mod3_H1_kernel_abelianization.py}
- Entrada: certificado integral da Etapa 347.
- Saída: \texttt{certificados/borromean_stage349_mod3_H1_kernel_abelianization.json}
- Verificação: eliminação gaussiana exata em \(\mathbb F_3\), inclusão \(\operatorname{im}D\subseteq\ker N\) e igualdade por dimensão.

**Classificação:** resultado exato no primeiro quociente abeliano finito de característica 3. A investigação deve agora avançar para quocientes não abelianos, possivelmente metabelianos, de \(K\).
