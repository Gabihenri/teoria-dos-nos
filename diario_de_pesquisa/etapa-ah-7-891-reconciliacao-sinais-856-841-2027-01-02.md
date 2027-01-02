# AH.7.891 — reconciliação dos sinais algébricos entre AH.856 e AH.841

**Data:** 02/01/2027  
**Estado:** CI aprovada; discrepância numérica reconciliada para os registros examinados.

## Diagnóstico

A comparação registro a registro foi executada sobre os mesmos 108 grupos globais de raízes algébricas e 214 combinações segmento-raiz. A primeira execução encontrou divergências em 106 tuplas de sinais de orientação e 38 tuplas de produtos coordenados. O rastreamento do código identificou que o avaliador da AH.841, em `verificadores/tn_v_008_event_classification.py`, percorria os coeficientes na ordem inversa na avaliação intervalar por Horner.

## Correção

O avaliador foi corrigido para percorrer os coeficientes de maior para menor grau, conforme o esquema de Horner. Commit: `0f939d7e768b2d8797a5bc67395fe1f6643dc0ea`.

## Resultado da CI

Workflow AH.891, run `53233588804`: **success**.

- 108 grupos globais de raízes;
- 214 combinações segmento-par/raiz examinadas;
- 0 divergências nos sinais de orientação;
- 0 divergências nos sinais dos produtos coordenados;
- 8 incidências finitas aceitas pelo auxiliar AH.856;
- 8 incidências finitas aceitas pelo auxiliar AH.841.

Os oito registros distribuem-se em quatro registros A–C e quatro B–C, agrupados em quatro pontos geométricos: dois pontos A–C e dois pontos B–C. Cada ponto é representado por dois registros de segmentos adjacentes. Não há registros A–B.

## Auditoria finita e reconciliação

A AH.841 corrigida passou na CI `53233588760` e classificou os 214 registros como:
- 0 interseções próprias;
- 8 contatos de extremidade;
- 206 registros sem interseção finita.

A AH.847 atualizada passou na CI `53233724333`, confirmando 214 registros em 108 clusters algébricos, 130 chaves de pares de segmentos e a mesma classificação finita.

## Limites

A reconciliação resolve a divergência de implementação dos sinais e dos resultados nos registros examinados. Não prova que o inventário de raízes seja temporalmente exaustivo, nem que não existam eventos fora da lista. Não demonstra constância do diagrama completo, isotopia planar relativa à fronteira ou isotopia ambiente tridimensional. A AH.854 permanece não homologada; a identificação da colagem original C15 e sua classe em `Wh(C15)` continuam em aberto.
