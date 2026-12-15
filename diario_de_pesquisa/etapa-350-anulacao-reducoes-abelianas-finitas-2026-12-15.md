# Etapa 350 — Anulação em todas as reduções abelianas finitas — 15/12/2026

## Resultado

A análise integral da Etapa 347 pode ser fortalecida: não apenas
\[
H^1(C_3,K_{\mathrm{ab}})=0
\quad\text{e}\quad
H^1(C_3,K_{\mathrm{ab}}/3K_{\mathrm{ab}})=0,
\]
mas
\[
\boxed{H^1(C_3,K_{\mathrm{ab}}/mK_{\mathrm{ab}})=0
\quad\text{para todo }m\ge1.}
\]

## Prova no reticulado livre

Na parte livre \(L\cong\mathbb Z^6\), seja \(F\) a matriz de \(\sigma\), e ponha
\[
D=F-I,\qquad N=I+F+F^2.
\]
A verificação exata dá \(ND=0\). As formas normais de Smith têm invariantes não nulos:
\[
\operatorname{SNF}(D): 1,1,1,1,\qquad
\operatorname{SNF}(N): 1,1.
\]
Logo \(\operatorname{im}D\) é um reticulado primitivo de posto 4. Além disso, \(\ker N\) é primitivo e tem posto \(6-2=4\). Como \(\operatorname{im}D\subseteq\ker N\), a igualdade de postos e a primitividade dão
\[
\operatorname{im}D=\ker N.
\]

A sequência exata de reticulados
\[
0\longrightarrow\ker N\longrightarrow L
\overset{N}{\longrightarrow}\operatorname{im}N\longrightarrow0
\]
cinde, pois \(\operatorname{im}N\) é livre. A sobrejeção \(D:L\to\ker N\) também cinde, pois \(\ker N\) é livre. Portanto a exatidão permanece após tensorizar por \(\mathbb Z/m\), para qualquer \(m\ge1\):
\[
\ker(N\bmod m)=\operatorname{im}(D\bmod m).
\]

## Parte de torção

A torção de \(K_{\mathrm{ab}}\) é \(\mathbb Z/2\). Sua redução módulo \(m\) é zero ou \(\mathbb Z/2\). Como 3 é invertível em \(\mathbb Z/2\), a cohomologia positiva de \(C_3\) nessa parte é nula.

Conclui-se o resultado para toda a abelianização finita.

## Significado para a investigação

Nenhum quociente abeliano finito de \(K\) pode detectar uma classe não trivial de \(H^1(C_3,K)\). A busca precisa sair da abelianização: o próximo alvo são quocientes não abelianos, começando por aproximações metabelianas ou nilpotentes finitas de característica 3.

Isso não prova que \(H^1(C_3,K)\) seja trivial.

## Certificação

- Script: \texttt{scripts/borromean_stage350_all_finite_abelian_coefficients.py}
- Certificado: \texttt{certificados/borromean_stage350_all_finite_abelian_coefficients.json}
- Entrada: matriz de ação e decomposição integral certificadas na Etapa 347.
- Verificação: formas de Smith exatas, inclusão de reticulados, primitividade e cisão das sequências.

**Classificação:** resultado integral uniforme para todas as reduções abelianas finitas; não é classificação da cohomologia não abeliana.
