# AH.7.731-C15 — invariantes algébricos dos modelos M1, M2 e M3

**Data:** 2027-01-01  
**Estado:** cálculos exatos registrados; CI dedicada a confirmar.

## Definições

Para \(\Gamma_i=\langle \Lambda=\mathbb Z^4,g_i\rangle\), com
\(g_iT_zg_i^{-1}=T_{H_i z}\) e \(g_i^2=T_{a_i}\), temos
\[
Z(\Gamma_i)=\{T_z:z\in\ker(H_i-I)\},\qquad
[\Gamma_i,\Gamma_i]=(H_i-I)\mathbb Z^4.
\]
A segunda igualdade decorre de \([g_i,T_z]=T_{(H_i-I)z}\), e a
holonomia \(C_2\) é abeliana. A igualdade para o centro usa \(H_i\ne I\):
nenhum elemento fora do reticulado pode centralizar todas as translações.
O reticulado de translações é característico pelo teorema de Bieberbach;
centro e subgrupo derivado são característicos em qualquer grupo.

## Centro e subgrupo derivado

Com \(e_1,\ldots,e_4\) a base padrão de \(\mathbb Z^4\):

- M1: \(Z(\Gamma_1)=\langle T_{e_3},T_{e_4}\rangle\cong\mathbb Z^2\);
  \([\Gamma_1,\Gamma_1]=\langle T_{-2e_1+2e_3},T_{-2e_2+6e_4}\rangle\cong\mathbb Z^2\).
- M2: \(Z(\Gamma_2)=\langle T_{e_2},T_{e_3}\rangle\cong\mathbb Z^2\);
  \([\Gamma_2,\Gamma_2]=\langle T_{-2e_1+3e_3},T_{2e_2-2e_4}\rangle\cong\mathbb Z^2\).
- M3: \(Z(\Gamma_3)=\langle T_{e_2},T_{e_3}\rangle\cong\mathbb Z^2\);
  \([\Gamma_3,\Gamma_3]=\langle T_{-2e_1+3e_3},T_{2e_2+e_3-2e_4}\rangle\cong\mathbb Z^2\).

Em cada caso, centro e derivado têm interseção trivial e a soma tem índice
4 no reticulado \(\mathbb Z^4\).

## Abelianização

A abelianização tem geradores \(e_1,e_2,e_3,e_4,g\), relações dadas
pelas colunas de \(H_i-I\) e pela relação \(2g=a_i\). A forma normal
de Smith da matriz de relações fornece:
\[
\Gamma_1^{ab}\cong\mathbb Z^2\oplus C_2\oplus C_2,
\]
\[
\Gamma_2^{ab}\cong\mathbb Z^2\oplus C_2,\qquad
\Gamma_3^{ab}\cong\mathbb Z^2\oplus C_2.
\]
Assim, M1 não é isomorfo abstratamente a M2 nem a M3, já que a
abelianização é invariante de isomorfismo. M2 e M3 têm os mesmos
invariantes calculados, em acordo com o isomorfismo afim explícito de
AH.726; a igualdade de invariantes, isoladamente, não prova isomorfismo.

## Subgrupos característicos

Os subgrupos \(\Lambda=\mathbb Z^4\), \([\Gamma_i,\Gamma_i]\) e
\(Z(\Gamma_i)\) são característicos. O primeiro é o reticulado de
translações (Bieberbach); os dois últimos são definidos intrinsecamente
pela estrutura de grupo.

## Limites

Os resultados referem-se exclusivamente aos grupos dos modelos M1–M3.
Não identificam a colagem original C15 com nenhum deles e não resolvem
\(Wh(C_{15})\). A CI verifica os cálculos aritméticos e os invariantes
de Smith; a justificativa de caracteristicidade usa o teorema de
Bieberbach e definições intrínsecas de grupo.
