# AH.7.758-C15 — critério de cociclo para levantamentos individuais

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53126441268`; job `verify` e etapa `Verify cochain criterion` concluídos com sucesso).

Para um par \((A,B)\in G\) e uma transformação central compatível
\(C\), define-se
\[
\Delta(u,v)=f(Au,Av)+C f(u,v).
\]
Um levantamento da forma
\(\Phi(u,z)=(Au,Cz+h(u))\) preserva a lei do grupo se
\[
h(u+v)+h(u)+h(v)=\Delta(u,v).
\]
Como \(V=\mathbb F_2^3\), uma solução quadrática explícita é
\[
h(u)=\sum_{i<j}u_i u_j\Delta(e_i,e_j),
\]
desde que \(\Delta(e_i,e_i)=0\) e
\(\Delta(e_i,e_j)=\Delta(e_j,e_i)\). O verificador testa essas
condições e a identidade de cobordo para todos os 64 pares
\((u,v)\in V^2\), para todas as transformações centrais enumeradas.

## Conclusão permitida

A etapa verifica o critério para a existência de levantamentos
individuais. Ela não escolhe uma seção homomórfica simultânea de
\(G\) e não decide a cisão da extensão. Os defeitos de composição
continuam a exigir uma correção global por elementos do núcleo.

Verificador: `verificadores/ah7758_c15_lift_cochain_criterion.py`.
Workflow: `.github/workflows/ah7758-c15-lift-cochain-criterion.yml`.
