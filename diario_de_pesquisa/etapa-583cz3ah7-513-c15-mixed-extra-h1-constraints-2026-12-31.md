# Etapa 583-CZ.3-AH.7.513-C15 — polarização e restrições de Cartan para produtos mistos

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7513_c15_mixed_extra_h1_constraints.py\`

## 1. Espaço de classes adicionais

Defina
\[
W_i=H^1(M_i;\mathbb F_2)/\operatorname{im}\big(H^1(M_i;\mathbb Z)\otimes\mathbb F_2\big).
\]
Pela AH.512, \(\dim W_1=2\) e \(\dim W_2=\dim W_3=1\), e o mapa diagonal \(u\mapsto u^2=Sq^1(u)\) é injetivo.

## 2. Simetria e polarização

Como o coeficiente é \(\mathbb F_2\), a comutatividade graduada em grau um implica
\[
u\smile v=-v\smile u=v\smile u.
\]
Além disso,
\[
(u+v)^2=u^2+v^2,
\]
de modo que os quadrados não detectam o produto misto \(u\smile v\).

Consequentemente, entre pares de geradores distintos de \(W_i\), existe:
- M1: um produto misto independente \(u_1u_2\);
- M2 e M3: nenhum par distinto, pois \(W_i\) tem dimensão um.

## 3. Restrição de Cartan

A fórmula de Cartan para \(Sq^1\) fornece
\[
Sq^1(u_1u_2)=Sq^1(u_1)u_2+u_1Sq^1(u_2)
=u_1^2u_2+u_1u_2^2.
\]
Assim, em M1 o Bockstein do produto misto é determinado pelos produtos de grau três à direita, mas esses produtos ainda não foram calculados. A identidade não determina por si só \(u_1u_2\).

## 4. Conclusão

**Demonstrado:** simetria dos produtos de grau um, polarização dos quadrados, número de produtos mistos independentes e identidade de Cartan.

**Em aberto:** o valor de \(u_1u_2\in H^2(M_1;\mathbb F_2)\), bem como produtos entre classes adicionais e classes integrais reduzidas. Nenhum valor é inferido apenas das operações \(Sq^1\).

Verificador: \`verificadores/ah7513_c15_mixed_extra_h1_constraints.py\`.


## Correção de escopo — AH.7.513 (31/12/2026)

O quociente \(W_i=H^1(F_2)/\operatorname{im}H^1(\mathbb Z)\) é útil para contar direções adicionais e para o mapa de quadrados, mas o produto cup **não desce automaticamente** a um mapa \(W_i\otimes W_i\to H^2(F_2)\): trocar um representante \(u\) por \(u+\alpha\), com \(\alpha\) integral reduzida, altera o produto com \(v\) pelo termo \(\alpha v\), ainda não calculado. Portanto, a afirmação “um único produto misto independente em M1” deve ser lida apenas para um par fixado de representantes complementares, não como um invariante canônico do quociente. Os produtos entre classes adicionais e classes integrais reduzidas também permanecem em aberto. As identidades de simetria, polarização e Cartan continuam válidas para representantes escolhidos. O verificador testa somente essas restrições formais e a contagem dos pares, não avalia um cociclo cup real.
