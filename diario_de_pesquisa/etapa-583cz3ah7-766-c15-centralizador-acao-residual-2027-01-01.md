# AH.7.766-C15 — centralizador da ação residual

**Data:** 2027-01-01  
**Estado:** homologada por CI (run `53127938713`; job `verify`, etapa `Verify residual conjugation action`, sucesso).

Nos casos não triviais, a AH.764–AH.765 dá a decomposição
\[
R\cong \mathbf 1\oplus V_{nat},
\]
com \(V_{nat}\) a representação natural de
\(S_3\cong GL(2,\mathbb F_2)\).

A álgebra de endomorfismos que comutam com a ação é
\[
\operatorname{End}_{S_3}(R)
\cong \mathbb F_2\times\mathbb F_2.
\]
Os termos cruzados são nulos: não há vetor fixo não nulo no módulo
natural, nem funcional linear não nulo invariável sob GL(2,2).
Além disso, o centralizador de GL(2,2) em M2(F2) é formado pelos
escalares; sobre F2, seu único elemento invertível é a identidade.
O mesmo vale no bloco trivial unidimensional. Portanto
\[
C_{GL(R)}(S_3)=\{I\}.
\]

O verificador não se limita à dedução por blocos: enumera os 168
automorfismos aditivos de R≅F2³ e testa diretamente quais comutam
com todos os elementos da imagem S3. Espera-se centralizador de
ordem um em M1 para k=1,…,8 e M2/M3 para k=2,…,8.
M2/M3 com k=1 têm quociente residual trivial e ficam fora dessa
afirmação tridimensional.

Isso classifica o centralizador no módulo residual finito, não o
centralizador da ação em C0 ou Γ(2), nem resolve a cisão integral.

Verificador: `verificadores/ah7762_c15_residue_conjugation_action.py`.
