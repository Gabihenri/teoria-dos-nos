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

## Estado

Implementação publicada; aguardando CI. Não antecipar conclusões numéricas antes da execução do verificador e dos testes.

## Escopo lógico

A análise é uma tabulação exata de um conjunto finito de cenários de perturbação e oito pares selecionados previamente. Não estabelece causalidade, probabilidades, invariantes topológicos, comportamento universal ou teoremas para grafos arbitrários. A seleção condicionada a resíduos não nulos também impede interpretar as frequências como representativas de todos os pares do grafo.
