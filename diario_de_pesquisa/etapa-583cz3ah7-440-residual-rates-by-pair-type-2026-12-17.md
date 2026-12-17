# Etapa 583-CZ.3-AH.7.440 — taxas de resíduos por classe geométrica de pares

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

A frequência de resíduos não nulos depende descritivamente da classe do par de arestas perturbadas — árvore–árvore, corda–árvore ou corda–corda — quando o denominador inclui todos os cenários válidos de cada classe?

## Método

Reutilizar os registros exatos de AH.7.429 e classificar cada par pela árvore-base AH.421, conforme a geometria de AH.7.434. Para cada classe, computar:
- número de cenários válidos;
- número e taxa de cenários com ao menos um resíduo não nulo;
- incidências de resíduo primário e secundário, separadamente;
- distribuição direcional dos cenários não nulos;
- número de pares distintos e pares com ao menos um resíduo;
- taxa individual por par, permitindo verificar concentração interna à classe.

A taxa principal usa como denominador todos os cenários válidos da classe. Canais primário e secundário podem coexistir no mesmo cenário e, portanto, não formam necessariamente uma partição.

## Conservação obrigatória

A soma entre classes deve recuperar 578 cenários válidos, 15 cenários com resíduo não nulo, 153 pares distintos e oito pares com ao menos um resíduo. A classe corda–corda deve permanecer sem resíduos não nulos, conforme o censo AH.7.434.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_440_residual_rates_by_pair_type.py`
- Testes: `scripts/tests/test_stage583cz3ah7_440_residual_rates_by_pair_type.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-440.yml`

## Estado

CI `50085618580` concluída com sucesso; cálculo integral e teste unitário aprovados. Resultados: árvore–árvore, 6/72 cenários (8,33%); corda–árvore, 9/286 (3,15%); corda–corda, 0/220 (0%). Os 15 cenários residuais distribuem-se em 6 árvore–árvore e 9 corda–árvore. A classe árvore–árvore afeta 3/21 pares; corda–árvore, 5/77; corda–corda, 0/55. Canal primário: 3 cenários corda–árvore; canal secundário: 6 árvore–árvore e 8 corda–árvore (canais podem coexistir). Resultado descritivo, condicionado à árvore-base AH.421 e ao censo finito.

## Escopo

Censo exato e finito de perturbações simultâneas ±1 no grafo ponderado AH.421. As classes dependem da árvore-base escolhida. Resultado descritivo, não causal, probabilístico, universal ou invariante topológico.
