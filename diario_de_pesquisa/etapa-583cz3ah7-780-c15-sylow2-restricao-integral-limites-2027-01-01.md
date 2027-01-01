# AH.7.780-C15 — subgrupos de Sylow 2 e limites da restrição integral

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53130649026`; job `verify`, etapa `Verify Sylow-2 restriction framework`, sucesso).

A extensão integral relevante tem forma
\[
1\to C_0\to E\to S_4\to1,
\]
com núcleo não finito e, nos casos analisados, contendo uma
componente \(\Gamma(2)\). A AH.779 não se transfere diretamente:
ela classificou extensões de S3 pelo módulo finito R, não extensões
de S4 pelo grupo C0.

S4 possui exatamente três subgrupos de Sylow 2, todos isomorfos a
D8, conjugados entre si e de índice 3. Para cohomologia de um
S4-módulo abeliano, a identidade transferência-restrição dá
\(\operatorname{cor}\circ\operatorname{res}=3\,id\).
Isso implica injetividade da restrição no subgrupo de Sylow 2
sobre a parte 2-primária (ou em grupos de cohomologia nos quais
multiplicação por 3 é injetiva). Não implica injetividade em
cohomologia arbitrária: multiplicação por 3 pode anular elementos
de 3-torção.

Além disso, C0 não é em geral um módulo abeliano: contém
\(\Gamma(2)\), que é não abeliano. A classificação da extensão
integral exige primeiro determinar a ação, a estrutura do núcleo
e o formalismo apropriado de extensão não abeliana. Portanto a
redução a D8 é um programa condicional, não uma solução da cisão.

O verificador enumera os subgrupos de ordem oito de S4, verifica
que são exatamente três, que cada um é D8 e que são conjugados.
Também registra a condição correta de transferência e o limite
da inferência.

Escopo: estrutura dos subgrupos de S4 e critério condicional de
restrição; não classifica a extensão integral nem Wh(C15).

Verificador: `verificadores/ah7780_c15_sylow2_integral_restriction_limits.py`.
