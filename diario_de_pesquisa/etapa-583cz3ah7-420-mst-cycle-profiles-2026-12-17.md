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

## Resultado homologado

A CI **50072385640** concluiu com sucesso; a execução duplicada **50072393414** também concluiu com sucesso. Ambas executaram o verificador e os testes, com **2 passed** (24,68 s e 25,56 s, respectivamente).

### Perfis obtidos

As duas árvores têm custo primário 15 e onze ciclos fundamentais.

| Métrica | Árvore mínima 1 (contém 0–1) | Árvore mínima 2 (contém 2–3) |
|---|---:|---:|
| Soma das rotas pela árvore | 76 | 68 |
| Soma dos custos das cordas | 56 | 56 |
| Soma dos custos totais dos ciclos fundamentais | **132** | **124** |
| Maior custo individual de ciclo | 16 | 16 |
| Cordas mais baratas que a rota na árvore | 8 | 7 |
| Empates | 1 | 2 |
| Cordas mais caras que a rota na árvore | 2 | 2 |

As árvores diferem apenas pelas arestas 0–1 e 2–3. Os custos das cordas são os mesmos em ambas; a diferença de oito unidades no agregado dos ciclos vem integralmente das rotas na árvore (76 contra 68).

### Interpretação

Embora as duas árvores sejam igualmente mínimas no objetivo primário (soma dos pesos das sete arestas = 15), elas não são equivalentes para o objetivo secundário definido como soma dos custos dos onze ciclos fundamentais. A árvore que contém 2–3 tem custo agregado 124, contra 132 da árvore que contém 0–1. Nesse critério secundário, ela é estritamente preferível, com redução de 8 (aproximadamente 6,06% em relação a 132).

A contagem de cordas mais baratas não deve ser usada isoladamente como critério: a primeira árvore tem uma corda a mais com economia positiva, mas seu agregado de custos de ciclos é pior. O agregado pondera também a magnitude das diferenças.

**Critério lexicográfico sugerido para a próxima etapa:** primeiro minimizar o custo da árvore (15); entre as duas minimizadoras, minimizar a soma dos custos dos ciclos fundamentais (124). Isso seleciona unicamente a árvore com aresta 2–3. A seleção é uma regra secundária de projeto para este grafo finito, não um teorema topológico.

Execuções:
- https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50072385640
- https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50072393414
