# AH.7.854 — auditoria algébrica dos cruzamentos entre fios

**Data:** 01/01/2027  
**Escopo:** pares de fios distintos A–B, A–C e B–C na candidata PL linear TN-V-008.  
**Estado:** verificador implementado; CI pendente.

A AH.853 reforçou a auditoria de simplicidade individual de cada fio. A AH.854 passa aos cruzamentos projetados entre fios distintos. Para cada par de fios e cada par de segmentos, constrói os quatro determinantes de orientação, isola e reconcilia raízes algébricas por máximo divisor comum, refina intervalos até separação estrita e avalia o indicador de cruzamento próprio nas células abertas adjacentes e no próprio instante algébrico.

Nos instantes algébricos, a rotina usa sinais exatos e produtos escalares para decidir incidências de extremos nos segmentos opostos. Também verifica degeneração de segmentos. A comparação do indicador de cruzamento antes, no evento e depois procura detectar criação, desaparecimento ou mudança de incidência de um cruzamento projetado.

**Limite:** a etapa não verifica ainda a informação de altura (qual fio passa por cima), a ausência de colisão espacial tridimensional, nem a extensão ambiente. O teste por par de segmentos é uma auditoria da projeção; a interpretação global como isotopia requer também a coerência dos dados de altura e a análise topológica correspondente.

Verificador: `verificadores/tn_v_008_interstrand_crossing_audit.py`. Workflow: `.github/workflows/tn-v-008-interstrand-crossing-audit.yml`.


## Diagnóstico CI — 01/01/2027 (não homologada)

As primeiras execuções falharam e levaram à correção da correspondência entre cada determinante de orientação e o extremo cuja incidência ele testa. A rotina AH.851 foi corrigida e reexecutada: CI `53195883348` **success**, mantendo 59 eventos, zero contatos extremo-segmento, zero candidatos a sobreposição e zero segmentos degenerados.

A auditoria inter-fios AH.854 permanece **não homologada**. A CI corrigida `53195876104` falhou de modo informativo: 394 pares de segmentos entre fios distintos, 214 raízes algébricas, 692 verificações de células adjacentes, 14 incidências extremo-segmento, 16 mudanças no indicador de cruzamento por par de segmentos e zero segmentos degenerados. Os indicadores por segmento podem mudar quando um cruzamento passa por um vértice da subdivisão PL; por isso, não se pode interpretar cada mudança isoladamente como criação ou desaparecimento de cruzamento. É necessário agrupar os eventos por instante algébrico e por ponto geométrico, deduplicando as incidências dos segmentos adjacentes.

Além disso, as contagens de cruzamentos estritos por segmentos nos extremos foram A–B: 1→1, A–C: 0→1 e B–C: 1→1. A discrepância A–C exige recontagem geométrica incluindo incidências em vértices e deduplicação de pontos; ainda não autoriza afirmar que a candidata preserva todos os cruzamentos projetados.

**Estado:** AH.854 é diagnóstico, não certificado. Próximo passo: reconstruir contagens de interseção por par de fios usando pontos geométricos únicos, tanto em (t=0,1) quanto nos eventos algébricos simultâneos; depois decidir se os 14 contatos são apenas passagens por vértices da subdivisão ou se há falha real na candidata.


## Addendum de correção da interpolação — 02/01/2027

A auditoria posterior mostrou que a função de orientação anterior não correspondia à interpolação linear das posições before/after. A correção matemática está registrada em `diario_de_pesquisa/correcao-formula-orientacao-interpolacao-PL-AH854-2027-01-02.md`; 1.576 polinômios foram comparados e, após a correção, todos coincidiram exatamente com a expansão direta.

As contagens antigas desta nota são históricas e não devem ser usadas como estado atual. Com a fórmula corrigida, o ledger global encontrou 12 pontos geométricos distintos: 11 interiores (AC=5, BC=6) e um ponto de fronteira em t=0. Os 11 pontos interiores têm duas incidências segmentares adjacentes e duas transições locais cada, totalizando 22 transições. O ponto de fronteira tem duas incidências, sem transição entre células interiores.

AH.886 foi revalidada (run 15, `53268918706`): 221 instantes globais, 443 células abertas, AB=AC=BC=1 em todas, 11 eventos de vértice preservando o cruzamento nas células adjacentes. AH.854 continua **NÃO HOMOLOGADA** porque as asserções originais de zero contato/zero transição falham com o filme corrigido. Nenhuma asserção original foi relaxada.
