# AH.7.776-C15 — extensões de S3 pelo módulo residual completo

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53130068484`; job `verify`, etapa `Verify extensions by residual module`, sucesso). A primeira execução falhou por contagem incorreta da ordem da extensão cindida; a correção para ordem 48 e a inversão dos levantamentos foram verificadas na execução seguinte.

Pela decomposição \(R=L\oplus V_{nat}\), com L trivial e
\(H^2(S_3,V_{nat})=0\), temos
\[
H^2(S_3,R)\cong H^2(S_3,L)\cong\mathbb F_2.
\]
Logo existem duas classes de equivalência de extensões de S3 por R
com a ação dada: uma cindida e uma não cindida.

A classe nula é \(R\rtimes S_3\), de ordem 24. A classe não nula
é construída levantando a extensão central não cindida
\(1\to C_2\to E_c\to S_3\to1\) da AH.775 e formando
\(V_{nat}\rtimes E_c\), onde E_c age em V_nat através de sua
projeção para S3. A ordem é 48; o núcleo da projeção para S3 é
\(V_{nat}\times C_2\cong R\), com a ação de conjugação correta:
trivial no fator C2 e natural no plano V_nat.

A extensão não cindida não admite seção: uma seção para o grupo
construído projetaria, após quocientar pelo fator V_nat, uma seção
para E_c→S3, contradizendo AH.775. O verificador testa leis de grupo,
ordens, núcleo, ação, seção da classe nula e a obstrução herdada
pela classe não nula.

Este é o cálculo completo de extensões do grupo finito S3 pelo
módulo residual R. Não classifica a extensão integral de C0 nem
a ação em Gamma(2).

Verificador: `verificadores/ah7776_c15_extensions_s3_residual_module.py`.
