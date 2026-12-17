# Etapa 583-CZ.3-AH.7.433 — decomposição direcional dos resíduos por geometria

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Motivação

A AH.7.432 homologou descritores geométricos para os oito pares que apresentam resíduos escalares não nulos na AH.7.429. A AH.7.433 pergunta se, dentro desses pares, o sinal e a magnitude dos resíduos dependem descritivamente da direção da perturbação simultânea `(±1, ±1)`.

## Método

1. Importar os registros completos da AH.7.429, preservando inclusive os cenários com resíduos nulos.
2. Restringir a análise aos oito pares selecionados pela condição de resíduo não nulo na AH.7.429 e descritos geometricamente na AH.7.432.
3. Identificar separadamente as quatro direções ordenadas `--`, `-+`, `+-` e `++`; a ordem corresponde à primeira e à segunda aresta do par.
4. Relacionar cada cenário aos descritores da AH.432: tipo corda–árvore ou árvore–árvore; comprimento/posição/distância ou distância mínima entre extremos.
5. Produzir perfis por par e tabelas agregadas por classe geométrica, sem inferência probabilística ou causal.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_433_directional_residual_profiles.py`
- Testes: `scripts/tests/test_stage583cz3ah7_433_directional_residual_profiles.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-433.yml`

## Otimização de desempenho e validação

A primeira execução (CI 50080320165) e a execução após a redução de cálculos duplicados (CI 50080625897) permaneceram sem concluir a etapa de cálculo. A inspeção da cadeia identificou que AH.7.427 chama a enumeração exaustiva de árvores geradoras repetidamente para cada cenário, embora a topologia do grafo permaneça fixa.

Na AH.7.425, a função `_enumerate` foi otimizada para enumerar e armazenar em cache, uma única vez por topologia, os conjuntos de arestas que formam árvores geradoras. Para cada perturbação, recalculam-se os pesos, o custo primário e o escore secundário apenas sobre essas árvores. A alteração preserva a enumeração exata e não usa aproximações. Commit: `1b452ab1d18afd284d67cf4452915c36f6ca09fb`.

O workflow AH.7.433 passou a observar explicitamente os scripts upstream AH.425, AH.427 e AH.428. Execução integrada após a otimização: CI 50081110601, ainda em andamento no último registro consultado. O log remoto ainda não estava disponível.

## Estado

Implementação publicada; validação computacional em andamento. Não antecipar conclusões numéricas nem homologar a etapa antes de o cálculo e os testes terminarem com sucesso.

## Escopo lógico

A análise é uma tabulação exata de um conjunto finito de cenários de perturbação e oito pares selecionados previamente. Não estabelece causalidade, probabilidades, invariantes topológicos, comportamento universal ou teoremas para grafos arbitrários. A seleção condicionada a resíduos não nulos também impede interpretar as frequências como representativas de todos os pares do grafo.
