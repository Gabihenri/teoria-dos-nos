# AH.7.771-C15 — homomorfismos equivariantes V4 → R

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53128966689`; job `verify`, etapa `Verify equivariant maps V4 to R`, sucesso).

Nos casos não triviais, o núcleo da ação residual é \(V_4\triangleleft
S_4\), e o quociente atua por \(S_3\). A etapa considera V4 como
módulo sobre \(\mathbb F_2\), via conjugação de S4, e R como módulo
residual \(\mathbf1\oplus V_{nat}\).

A teoria de módulos simples prevê
\[
\operatorname{Hom}_{S_3}(V_4,R)
\cong \operatorname{Hom}_{S_3}(V_{nat},
\mathbf1\oplus V_{nat})
\cong \mathbb F_2.
\]
Logo existem exatamente dois homomorfismos equivariantes: o nulo e
um único não nulo, que identifica V4 com o plano natural de R. Não
há componente na reta trivial.

O verificador constrói a ação de conjugação de cada elemento de G
sobre V4, enumera as 64 aplicações lineares V4→R (escolhendo as
imagens de dois geradores) e testa diretamente a equivariança para
todos os elementos de G e todos os vetores de V4. Também confirma
que a aplicação não nula é injetiva e tem imagem de ordem quatro.

Escopo: representação residual finita dos modelos auxiliares. Não
se identifica V4 com subgrupo de C15, nem se deduz a cisão da extensão
integral ou qualquer valor de Wh(C15).

Verificador: `verificadores/ah7762_c15_residue_conjugation_action.py`.
