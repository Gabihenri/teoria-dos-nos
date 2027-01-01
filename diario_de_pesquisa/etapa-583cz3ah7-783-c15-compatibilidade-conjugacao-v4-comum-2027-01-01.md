# AH.7.783-C15 — compatibilidade das ações de conjugação sobre V4

**Data:** 2027-01-01  
**Estado:** homologada por CI corrigida (run `53131275927`; job `verify`, etapa `Verify shared V4 conjugation compatibility`, sucesso). As primeiras execuções identificaram ajustes na enumeração de GL(2,2) e na contagem da ação não trivial; ambos foram corrigidos.

Os três Sylow D8 compartilham o mesmo subgrupo normal V4.
Como V4 é abeliano, sua ação interna por conjugação é trivial.
Cada Sylow induz, portanto, uma involução não trivial em
\(\operatorname{Aut}(V_4)\cong GL(2,2)\cong S_3\).
As três restrições são distintas; quaisquer duas involuções
distintas geram todo GL(2,2).

A ação global de S4 sobre V4 por conjugação tem núcleo exatamente
V4 e imagem GL(2,2), de ordem seis. Assim, as três ações locais
não são escolhas independentes: são restrições de uma única ação
global compatível. Isso identifica a compatibilidade no V4 comum
no nível da ação, mas não resolve a compatibilidade dos cociclos
de uma extensão com núcleo C0.

O verificador constrói V4 e os três Sylow D8, calcula as matrizes
de conjugação numa base de V4, verifica a imagem global e compara
as restrições locais.

Escopo: ação finita de S4 sobre V4. Não classifica extensões não
abelianas por C0 nem decide a cisão integral.

Verificador: `verificadores/ah7783_c15_shared_v4_conjugation_compatibility.py`.
