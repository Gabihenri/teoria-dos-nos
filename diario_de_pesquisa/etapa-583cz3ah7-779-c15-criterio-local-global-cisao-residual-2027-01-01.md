# AH.7.779-C15 — critério local-global de cisão da extensão residual

**Data:** 2027-01-01  
**Estado:** homologada por CI corrigida (run `53130443639`; job `verify`, etapa `Verify local-global splitting criterion`, sucesso). A primeira execução falhou por erro de representação da seção cindida; o verificador foi corrigido e a execução seguinte passou.

As etapas AH.776–AH.778 estabelecem
\(H^2(S_3,R)\cong\mathbb F_2\), com a classe não nula detectada
por restrição a qualquer subgrupo de reflexão \(C_2\le S_3\).
Cada um desses subgrupos tem índice 3; logo
\(\operatorname{cor}\circ\operatorname{res}=3\,id=id\)
em F2-cohomologia, e a restrição é injetiva.

Consequentemente, para uma extensão de S3 com o módulo R e a ação
fixada nesta pesquisa, a classe de extensão é nula se e somente se
a restrição a um (equivalentemente, a cada) subgrupo de reflexão C2
é cindida. A classe nula restringe-se cindidamente a todos; a classe
não nula não se cinde em nenhum deles. A restrição a C3 não detecta
a classe.

Este é um critério local-global completo para a família finita
classificada por H²(S3,R)≅F2. Não se aplica automaticamente à
extensão integral \(1\to C_0\to E\to S_4\to1\), cuja ação,
coeficientes e grupo de quociente são diferentes.

O verificador reúne as duas classes explícitas, os três subgrupos
de reflexão e a identidade de transferência-restrição.

Verificador: `verificadores/ah7779_c15_local_global_splitting_criterion.py`.
