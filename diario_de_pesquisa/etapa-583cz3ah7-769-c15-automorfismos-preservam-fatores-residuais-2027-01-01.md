# AH.7.769-C15 — automorfismos que preservam os fatores residuais

**Data:** 2027-01-01  
**Estado:** homologada por CI corrigida (run `53128590367`; job `verify`, etapa `Verify factor-preserving residual automorphisms`, sucesso). A execução anterior falhou por ordenação da codificação de conjugação; a correção foi validada.

Considere \(R=L\oplus P\), onde L é a reta trivial e P o plano
natural simples de \(S_3\). Como L e P são os únicos submódulos
próprios não nulos invariantes, qualquer automorfismo que preserve
cada fator pertence ao estabilizador em blocos:
\[
\operatorname{Stab}_{GL(R)}(L,P)
\cong GL(L)\times GL(P)
\cong GL(1,2)\times GL(2,2)
\cong S_3.
\]
Sua ordem é seis, e AH.767 identifica esse estabilizador com o
normalizador da imagem residual.

Em contraste, os automorfismos que comutam com a ação são as unidades
de \(\operatorname{End}_{S_3}(R)\cong F_2\times F_2\). Como
\(F_2^\times=\{1\}\), resulta
\[
\operatorname{Aut}_{S_3}(R)=\{I\}.
\]
A conjugação pelo normalizador induz todos os seis automorfismos
de \(S_3\); assim, no caso residual não trivial, o mapa
\(N_{GL(R)}(S_3)\to\operatorname{Aut}(S_3)\) é um isomorfismo.

O verificador enumera GL(3,2), testa o estabilizador dos fatores,
as unidades do anel de endomorfismos e a imagem da conjugação
no grupo de automorfismos da imagem S3. Casos M2/M3 com k=1 têm
quociente residual trivial e não entram na classificação de R=F2³.

Escopo: apenas o módulo residual finito. Não se conclui nada sobre
o normalizador em Aut(C0), a ação sobre Gamma(2), ou a cisão da
extensão integral.

Verificador: `verificadores/ah7762_c15_residue_conjugation_action.py`.
