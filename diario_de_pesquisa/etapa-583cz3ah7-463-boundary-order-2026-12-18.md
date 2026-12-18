# Etapa 583-CZ.3-AH.7.463 — preservação da ordem cíclica de fronteira — 18/12/2026

**Branch:** `research/ah7-463-boundary-order-certificate`  
**Base:** AH.7.462, branch `research/ah7-462-planar-embedding-faces`.

## Definição
Um patch é descrito por uma palavra cíclica de portos distintos e por um emparelhamento dos portos em fios/arcos. Como não há porto inicial privilegiado, a igualdade de ordem é considerada módulo rotação cíclica, mas não módulo reflexão: a orientação da fronteira é fixa.

## Critério
O certificado exige igualdade do conjunto de portos, igualdade da ordem cíclica orientada módulo rotação e igualdade do emparelhamento de terminais. Cada porto deve aparecer exatamente uma vez no emparelhamento.

## Verificação computacional
Quatro fixtures sintéticas: patch R3 abstrato com seis terminais; mudança apenas do ponto inicial cíclico; emparelhamento terminal alterado; inversão da orientação da fronteira. Testes adversariais rejeitam portos repetidos, ausentes, externos e usados mais de uma vez.

## Resultado e limites
**Demonstrado para os registros finitos de teste:** o algoritmo reconhece rotações cíclicas como a mesma ordem orientada e rejeita reflexões e mudanças no emparelhamento.

O certificado não demonstra que os patches codificados sejam embeddings geometricamente realizáveis nem que uma transformação seja isotopia no disco. A fixture R3 não inclui sinais de cruzamento ou dados over/under; esses dados são tratados em outro verificador. Nada nesta etapa reconstrói a figura G2 ou resolve a objeção de isotopia relativa.

## Artefatos
- `docs/boundary-order-preservation-AH7-463.md`
- `data/boundary_order_fixtures_AH7_463.json`
- `scripts/verify_boundary_order_AH7_463.py`
- `scripts/tests/test_boundary_order_AH7_463.py`
- workflow CI dedicado.
