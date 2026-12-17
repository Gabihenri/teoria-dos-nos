# Etapa 583-CZ.3-AH.7.430 — localização estrutural dos pares com resíduo não nulo

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

Os oito pares de arestas identificados na AH.7.429 compartilham uma característica estrutural? Em particular, os pares com resíduo escalar não nulo tendem a conter arestas incidentes, ou a pertencer à árvore-base AH.421?

## Método

Reutilizar os registros de resíduos da AH.7.429 e selecionar os cenários em que pelo menos um dos dois resíduos escalares é não nulo. Agrupar por par não ordenado de arestas e classificar cada par por:
1. incidência: as duas arestas compartilham um vértice;
2. número de arestas pertencentes à árvore-base AH.421;
3. frequência de cenários não nulos por par.

Árvore-base fixa: `(0,2), (1,3), (2,3), (2,4), (2,7), (4,5), (6,7)`.

## Implementação

- Verificador: `scripts/verify_stage583cz3ah7_430_interaction_pair_structure.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_430_interaction_pair_structure.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-430.yml`.
- A etapa reutiliza a enumeração AH.7.429 e não altera os pesos, a árvore-base ou os critérios de otimização.

## Estado

CI pendente. Nenhum resultado estrutural final será declarado antes da inspeção dos logs e dos testes.

## Limites

A classificação descreve somente os pares de arestas que exibiram resíduos escalares não nulos no conjunto finito AH.7.429. Incidência de arestas e pertença à árvore-base não estabelecem causalidade nem um invariante topológico.
