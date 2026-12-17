# Etapa 583-CZ.3-AH.7.420 — perfis de ciclos fundamentais nas duas árvores mínimas

**Data:** 17/12/2026  
**Pré-requisitos:** AH.7.412 (base de ciclos), AH.7.418 (custos dos ciclos), AH.7.419 (enumeração exaustiva das árvores mínimas).

## Pergunta

As duas árvores geradoras mínimas encontradas na AH.419 produzem perfis de custos diferentes para os onze ciclos fundamentais? Qual delas organiza melhor as alternativas Nielsen entre cordas e rotas na árvore?

## Método

- Reconstruir as duas árvores mínimas certificadas pela AH.419.
- Para cada árvore, identificar as onze cordas não pertencentes à árvore.
- Encontrar a rota única na árvore entre as extremidades de cada corda.
- Comparar o custo da rota com o custo do transporte direto pela corda.
- Calcular custo agregado, custo máximo por ciclo e contagem de cordas mais baratas, empatadas ou mais caras que as rotas na árvore.

## Critério de aprovação

- Exatamente duas árvores mínimas, cada uma com custo 15 e sete arestas.
- Onze ciclos fundamentais por árvore.
- Classificação das onze cordas por perfil.
- Soma dos custos dos ciclos igual à soma das rotas na árvore com a soma das cordas.

## Limites

A comparação é restrita às duas árvores mínimas do grafo finito e aos pesos dos certificados Nielsen existentes. Não prova que esses certificados sejam globalmente mínimos em movimentos Nielsen, nem uma propriedade geral de Aut(F5).

## Arquivos

- `scripts/verify_stage583cz3ah7_420_mst_cycle_profiles.py`
- `scripts/tests/test_stage583cz3ah7_420_mst_cycle_profiles.py`
- `.github/workflows/verify-stage583cz3ah7-420.yml`

Resultado aguardando CI.
