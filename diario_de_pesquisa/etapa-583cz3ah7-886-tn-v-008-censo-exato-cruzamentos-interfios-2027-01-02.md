# AH.7.886 — censo exato dos cruzamentos inter-fios em todas as células do filme PL

**Data:** 02/01/2027  
**Estado:** HOMOLOGADA no escopo de preservação da contagem de cruzamentos projetados; CI `53229141457` (success).  
**Dependências:** AH.7.855 (censo geométrico dos extremos), AH.7.856 (agrupamento global dos eventos), AH.7.858 (levantamento espacial, alturas constantes distintas).

## 1. Problema

A AH.854 havia detectado mudanças nos indicadores por par de segmentos, mas esses indicadores não são invariantes quando um cruzamento passa por um vértice da subdivisão PL. A AH.855 mostrou que os diagramas extremos têm um ponto geométrico único por par de fios; a AH.856 agrupou os eventos algébricos intermediários em cinco pontos geométricos únicos. Faltava verificar a contagem de cruzamentos em todas as células abertas do parâmetro e relacionar cada evento de vértice às células adjacentes.

## 2. Método exato

O verificador `verificadores/tn_v_008_interstrand_crossing_census.py` reutiliza a parametrização racional comum e a reconciliação exata de raízes da AH.854/AH.856. Para cada par A–B, A–C e B–C, reúne os polinômios de orientação de todos os pares de segmentos e constrói a partição global do intervalo do parâmetro.

Em cada célula aberta, escolhe um ponto racional e conta interseções próprias por coordenadas racionais exatas, deduplicando incidências segmentares pelo ponto geométrico. Em cada instante algébrico, usa sinais algébricos exatos e igualdade algébrica de coordenadas para agrupar os contatos de vértice; então compara os resultados nas células imediatamente anterior e posterior.

## 3. Resultado da CI 53229141457

- 108 instantes algébricos globais distintos.
- 217 células abertas verificadas.
- Em todas as células: exatamente um cruzamento geométrico para cada par A–B, A–C e B–C.
- Cinco eventos geométricos mediados por vértices: três do par A–C e dois do par B–C; nenhum do par A–B.
- Em cada um dos cinco eventos, as células adjacentes mantêm um cruzamento para o par correspondente.
- O verificador terminou com **PASS**.

Os cinco eventos são passagens de um cruzamento pelo vértice da subdivisão: não são criação nem desaparecimento de cruzamento. O diagnóstico segmentar bruto da AH.854, portanto, não pode ser interpretado como mudança topológica sem deduplicação geométrica.

## 4. Limites e classificação

**Demonstrado neste escopo:** preservação da contagem de cruzamentos projetados para cada par de fios em todas as 217 células abertas, com classificação dos cinco eventos de vértice e comparação das células adjacentes.

**Não demonstrado por esta etapa isoladamente:** coerência completa da ordem over/under durante o filme, ausência de colisões espaciais em cada instante crítico ou uma isotopia ambiente explícita. O levantamento de alturas distintas da AH.858 é uma dependência relevante, mas esta etapa não o reexecuta como parte do mesmo certificado composto.

**AH.854 permanece NÃO HOMOLOGADA.** AH.886 é um certificado positivo e mais preciso para a contagem geométrica projetada; não deve ser apresentado como homologação automática da auditoria inter-fios completa. A identificação original da colagem C15 e a classe em `Wh(C15)` continuam em aberto.
