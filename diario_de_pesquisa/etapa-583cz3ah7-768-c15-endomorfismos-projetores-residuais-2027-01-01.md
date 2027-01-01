# AH.7.768-C15 — endomorfismos equivariantes e projetores

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53128336351`; job `verify`, etapa `Verify equivariant endomorphism ring`, sucesso).

Para a representação residual \(R=\mathbf1\oplus V_{nat}\), com
\(V_{nat}\) natural e simples sobre \(\mathbb F_2\), os módulos
trivial e natural são simples e não isomorfos. Logo os homomorfismos
cruzados são nulos. O anel de endomorfismos equivariantes é
\[
\operatorname{End}_{S_3}(R)
\cong \mathbb F_2\times\mathbb F_2.
\]
Ele tem exatamente quatro elementos e quatro idempotentes:
\[
(0,0),\ (1,0),\ (0,1),\ (1,1).
\]
Os dois idempotentes não triviais são as projeções sobre a reta
trivial e o plano natural. Assim, a decomposição é única como
decomposição em componentes isótipas: a parte trivial e a parte
natural são intrinsecamente determinadas pela ação.

O verificador enumera os 512 endomorfismos lineares de R, testa
equivariança com todos os elementos da imagem S3, e calcula os
idempotentes por composição. Espera-se quatro endomorfismos
equivariantes, com imagens de cardinalidades 1, 2, 4 e 8 para os
quatro projetores/escalares (ranks 0,1,2,3).

O resultado vale apenas para o módulo residual finito R; não
classifica End_{C0}(...) nem a ação no subgrupo infinito Gamma(2).

Verificador: `verificadores/ah7762_c15_residue_conjugation_action.py`.
