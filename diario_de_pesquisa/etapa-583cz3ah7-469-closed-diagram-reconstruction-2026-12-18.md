# Etapa 583-CZ.3-AH.7.469 — reconstrução de diagramas fechados — 18/12/2026

**Branch:** `research/ah7-469-closed-diagram-reconstruction`  
**Base:** AH.7.468, branch `research/ah7-468-oriented-crossing-decoration`.

## Integração com as etapas anteriores
AH.7.468 define a decoração local de cada cruzamento. O validador genérico de tangles existente no repositório já trata conectividade por arcos e fluxo OUT/IN; a auditoria paralela PR #1 reforça a continuidade de fluxo em cada strand. Esta etapa não duplica aquele verificador: restringe-se a diagramas fechados e usa a mesma ideia de endpoints orientados, acrescentando a reconstrução de componentes.

## Construção
Cada par de darts de uma strand tem um dart de entrada e um de saída. O dart de saída é ligado por um arco ao dart de entrada seguinte. A composição “atravessar o cruzamento pela strand” + “seguir o arco” define uma permutação dos darts de entrada. As órbitas são componentes orientadas fechadas. Cada visita emite crossing ID, O/U e sinal, formando palavras de Gauss assinadas e orientadas.

## Fixture e testes
Fixture inteiramente sintética com dois cruzamentos e duas componentes fechadas. Oito testes: contagem de componentes e cruzamentos, ocorrência dupla de cada crossing, preservação O/U, endpoint ausente, endpoint duplicado, fluxo incorreto, sinal local incorreto e rejeição de esquema com fronteira.

## Limites
A reconstrução só certifica os dados combinatórios fornecidos. Não demonstra realizabilidade planar, não normaliza diagramas sob relabeling, não prova equivalência Reidemeister e não reconstrói G2. A palavra de Gauss produzida é uma representação derivada, não uma nova transcrição independente da fonte.
