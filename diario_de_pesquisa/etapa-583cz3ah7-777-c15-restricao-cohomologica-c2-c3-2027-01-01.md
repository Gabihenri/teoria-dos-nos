# AH.7.777-C15 — restrição da classe de extensão a C2 e C3

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53130168252`; job `verify`, etapa `Verify restriction to C2 and C3`, sucesso).

A classe não nula em \(H^2(S_3,R)\) vem do fator trivial
\(L\cong\mathbb F_2\). Como \(H^2(C_3,\mathbb F_2)=0\),
sua restrição ao subgrupo de rotações C3 é nula. Na construção
explícita da AH.776, a rotação possui levantamento de ordem três,
fornecendo uma seção para a restrição a C3.

Em contraste, a restrição a cada subgrupo de reflexão C2 é não
cindida. Todo levantamento de uma reflexão tem coordenada C4 ímpar;
seu quadrado tem coordenada C4 igual a 2, logo é não identidade.
Assim nenhum levantamento pode ser uma involução e não existe seção
para a restrição a C2.

A restrição a C2 detecta a classe não nula de
\(H^2(S_3,\mathbb F_2)\), enquanto a restrição a C3 se anula.
O verificador testa todos os levantamentos de cada uma das três
reflexões e a seção explícita sobre C3.

Escopo: extensão finita auxiliar por R; não é uma obstrução calculada
para a extensão integral de C0 ou Gamma(2).

Verificador: `verificadores/ah7777_c15_restriction_to_c2_c3.py`.
