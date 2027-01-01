# AH.7.759-C15 — equações de composição para uma seção global

**Data:** 2027-01-01  
**Estado:** primeira execução falhou por referê

AH.7.759-C15: verificador homologado por CI dedicada (run `53126693609`; job `verify` e etapa `Verify pairwise section equations` concluídos com sucesso). O resultado certifica a enumeração de compatibilidade par a par; não prova existência de seção global.ncia incorreta à base canônica (`ah.E` em vez de `E`); corrigido em commit `acb1bbec6bbe60ade7fef6fc12936fbd26f02182`. Nova execução `53126693609` em andamento.

Para cada \(g=(A_g,B_g)\in G\), a AH.758 constrói candidatos
\(s(g)=(A_g,C_g,h_g)\) que levantam individualmente o automorfismo.
A composição é
\[
s(g)s(h)(u,z)=
(A_gA_hu,\ C_gC_hz+C_gh_h(u)+h_g(A_hu)).
\]
Uma seção homomórfica requer, simultaneamente para todos \(g,h\),
\[
C_{gh}=C_gC_h,\qquad
h_{gh}(u)=C_gh_h(u)+h_g(A_hu).
\]
A etapa enumera as escolhas centrais compatíveis e testa a existência
de escolhas para cada par, usando comparação exata nos elementos
de \(V\times Z\).

## Interpretação

Compatibilidade par a par é necessária, mas não suficiente para uma
seção global: as escolhas para um mesmo elemento \(g\) precisam
ser as mesmas em todas as equações que o envolvem. A etapa não
declara cisão nem não cisão.

Verificador: `verificadores/ah7759_c15_pairwise_section_equations.py`.
Workflow: `.github/workflows/ah7759-c15-pairwise-section-equations.yml`.
