# AH.7.778-C15 — critério de detecção por restrição de índice ímpar

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53130314016`; job `verify`, etapa `Verify odd-index restriction detection`, sucesso).

Para cada subgrupo de reflexão \(H\cong C_2\) em \(S_3\),
temos \([S_3:H]=3\), índice ímpar. Para cohomologia com
coeficientes em \(\mathbb F_2\), vale a identidade
\[
\operatorname{cor}_H^{S_3}\circ
\operatorname{res}_H^{S_3}
=[S_3:H]\,\mathrm{id}
=\mathrm{id}.
\]
Logo a restrição é injetiva em todos os graus. Em particular,
a classe não nula de \(H^2(S_3,\mathbb F_2)\) é detectada em
cada subgrupo de reflexão C2. Isso dá uma explicação geral para
o teste explícito AH.777.

Para o subgrupo de rotações C3, o índice é 2, não ímpar, e
\(H^2(C_3,\mathbb F_2)=0\); portanto a restrição se anula.
O contraste entre C2 e C3 não é acidental: o subgrupo de índice
ímpar detecta a classe 2-primária.

O verificador confirma a estrutura dos subgrupos, seus índices e
a condição algébrica usada. A identidade transferência-restrição
é o argumento matemático geral; o script não pretende substituir
uma prova abstrata de transferência.

Escopo: cohomologia finita de S3 com coeficientes F2. Não é um
critério automático para a extensão integral original de C15.

Verificador: `verificadores/ah7778_c15_odd_index_restriction_detection.py`.
