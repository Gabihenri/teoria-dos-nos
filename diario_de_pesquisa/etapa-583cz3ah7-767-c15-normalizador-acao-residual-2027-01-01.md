# AH.7.767-C15 — normalizador da ação residual

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53128168444`; job `verify`, etapa `Verify residual action normalizer`, sucesso).

Nos casos não triviais, a representação residual é
\[
R=\mathbf1\oplus V_{nat},\qquad
S_3\hookrightarrow GL(R),\quad
V_{nat}\cong\mathbb F_2^2.
\]
AH.765 identificou unicamente a reta fixa e o plano natural como
submódulos próprios invariantes. Logo qualquer automorfismo de R que
normalize a imagem de S3 deve preservar ambos os subespaços. Como a
decomposição é direta, tal automorfismo é bloco-diagonal. O bloco na
reta é a identidade (GL(1,2) é trivial), enquanto o bloco no plano
pode ser qualquer elemento de GL(2,2). Portanto, teoricamente,
\[
N_{GL(R)}(S_3)=GL(2,2)\cong S_3,
\qquad |N_{GL(R)}(S_3)|=6.
\]
Como a imagem residual já é todo GL(2,2) no bloco natural, o
normalizador coincide com a própria imagem.

O verificador enumera os 168 elementos de GL(3,2), calcula por
conjugação o normalizador da imagem de S3, verifica sua ordem seis,
a igualdade com a imagem e a preservação da reta fixa e do plano
natural. M2/M3 com k=1 têm quociente residual trivial e não entram
na afirmação tridimensional.

Este resultado refere-se exclusivamente à representação finita em R;
não classifica o normalizador em Aut(C0), nem a ação sobre Gamma(2),
nem resolve a cisão da extensão integral.

Verificador: `verificadores/ah7762_c15_residue_conjugation_action.py`.
