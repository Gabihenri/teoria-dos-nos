# Etapa 583-CZ.3-AH.7.472 — auditoria exaustiva das atualizações de corte

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

A identidade de atualização do corte fundamental demonstrada em AH.471 vale para todas as trocas de base de uma aresta no grafo ponderado da instância, ou apenas para as duas trocas que aparecem no envelope secundário?

## Método

O verificador enumera:
1. todas as árvores geradoras da instância;
2. todos os pares ordenados de arestas distintas (e,f\in T), mantendo (e) e removendo (f);
3. as três componentes de (T-\{e,f\});
4. ambas as escolhas possíveis para o componente (W);
5. todas as arestas não pertencentes a (T) que conectam (W) ao terceiro componente (B).

Para cada testemunha válida, constrói (T'=T-f+g), calcula diretamente os coeficientes de sensibilidade por fronteiras dos cortes e compara a variação com a diferença das fronteiras dos acordes comuns, excluindo as duas arestas trocadas.

## Identidade auditada

Com (A\mid B) como corte de (T-e), e (U\mid(W\cup B)) como corte de (T'-e), as contribuições especiais são:
- (g): acorde no corte antigo, mas árvore em (T');
- (f): árvore em (T), mas acorde no corte novo.

Ambas contribuem com uma unidade e se cancelam na diferença. O restante da variação vem apenas dos outros acordes que cruzam um corte e não o outro.

## Artefatos

- Verificador: `scripts/verify_stage583cz3ah7_472_all_exchange_cut_updates.py`
- Testes: `scripts/tests/test_stage583cz3ah7_472_all_exchange_cut_updates.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-472.yml`

## Limites epistemológicos

A demonstração abstrata é AH.471. AH.472 verifica exaustivamente o domínio de trocas de uma aresta na instância finita. A contagem e as distribuições pertencem ao grafo auxiliar e ao funcional de sensibilidade; não são propriedades topológicas de nós ou enlaces. A auditoria não estabelece que todas as trocas ocorram em minimizadores do envelope secundário.

## Homologação

Pendente de cálculo integral, artefato e CI verde.
