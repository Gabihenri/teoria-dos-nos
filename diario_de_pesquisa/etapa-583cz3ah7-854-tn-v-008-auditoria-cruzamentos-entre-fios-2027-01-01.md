# AH.7.854 — auditoria algébrica dos cruzamentos entre fios

**Data:** 01/01/2027  
**Escopo:** pares de fios distintos A–B, A–C e B–C na candidata PL linear TN-V-008.  
**Estado:** verificador implementado; CI pendente.

A AH.853 reforçou a auditoria de simplicidade individual de cada fio. A AH.854 passa aos cruzamentos projetados entre fios distintos. Para cada par de fios e cada par de segmentos, constrói os quatro determinantes de orientação, isola e reconcilia raízes algébricas por máximo divisor comum, refina intervalos até separação estrita e avalia o indicador de cruzamento próprio nas células abertas adjacentes e no próprio instante algébrico.

Nos instantes algébricos, a rotina usa sinais exatos e produtos escalares para decidir incidências de extremos nos segmentos opostos. Também verifica degeneração de segmentos. A comparação do indicador de cruzamento antes, no evento e depois procura detectar criação, desaparecimento ou mudança de incidência de um cruzamento projetado.

**Limite:** a etapa não verifica ainda a informação de altura (qual fio passa por cima), a ausência de colisão espacial tridimensional, nem a extensão ambiente. O teste por par de segmentos é uma auditoria da projeção; a interpretação global como isotopia requer também a coerência dos dados de altura e a análise topológica correspondente.

Verificador: `verificadores/tn_v_008_interstrand_crossing_audit.py`. Workflow: `.github/workflows/tn-v-008-interstrand-crossing-audit.yml`.
