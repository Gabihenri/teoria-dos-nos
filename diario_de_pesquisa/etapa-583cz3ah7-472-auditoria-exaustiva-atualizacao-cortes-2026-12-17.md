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

## Resultado computacional observado

A execução integral enumerou **8.712 árvores geradoras** e **1.860.912 testemunhas ordenadas de troca válida**. Foram encontradas trocas envolvendo todas as 18 arestas como aresta retirada. Em todas as testemunhas, a identidade de atualização do corte foi satisfeita exatamente.

Distribuição de \(m_T(e)-m_{T'}(e)\), isto é, inclinação antiga menos inclinação nova:

| Variação | Ocorrências |
|---:|---:|
| -8 | 432 |
| -7 | 4.320 |
| -6 | 18.160 |
| -5 | 54.896 |
| -4 | 99.896 |
| -3 | 142.800 |
| -2 | 199.960 |
| -1 | 221.136 |
| 0 | 262.480 |
| +1 | 205.280 |
| +2 | 257.728 |
| +3 | 216.000 |
| +4 | 108.368 |
| +5 | 53.056 |
| +6 | 13.408 |
| +7 | 2.560 |
| +8 | 432 |

A maior variação absoluta observada foi 8. A distribuição é assimétrica em vários valores, apesar da igualdade das frequências extremas em ±8. Isso é uma descrição do espaço enumerado, não uma lei probabilística: as testemunhas não foram amostradas aleatoriamente e podem compartilhar a mesma árvore ou corte.

O custo primário da MST-base permanece 15, com duas árvores minimizadoras.

## Artefatos

- Verificador: `scripts/verify_stage583cz3ah7_472_all_exchange_cut_updates.py`
- Testes: `scripts/tests/test_stage583cz3ah7_472_all_exchange_cut_updates.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-472.yml`

## Limites epistemológicos

A demonstração abstrata é AH.471. AH.472 verifica exaustivamente o domínio de trocas de uma aresta na instância finita. A contagem e as distribuições pertencem ao grafo auxiliar e ao funcional de sensibilidade; não são propriedades topológicas de nós ou enlaces. A auditoria não estabelece que todas as trocas ocorram em minimizadores do envelope secundário.

## Homologação

**Homologada** na CI `50111315871`: cálculo integral concluído, artefato `ah472-all-exchange-cut-updates` publicado e três testes unitários aprovados. A auditoria confirmou as 1.860.912 testemunhas sem divergências.


## Nota de revisão metodológica — 17/12/2026

Uma auditoria posterior identificou que o enumerador histórico não verificava a conectividade de (T-f+g) em cada orientação. Portanto, as 1.860.912 configurações descritas acima não podem, em conjunto, ser chamadas de trocas válidas de árvore. A etapa AH.477 classifica separadamente as candidatas conectadas e desconectadas; AH.476 restringe a identidade de fronteira ao subconjunto conectado. Até a conclusão dessa auditoria, a homologação computacional original permanece registrada, mas a interpretação de “todas as trocas válidas” fica suspensa.

## Resultado da auditoria de conectividade AH.477

A AH.477 foi homologada na CI `50114566300`. Das 1.860.912 configurações anteriormente chamadas de trocas, 828.696 produzem árvores geradoras e 1.032.216 produzem grafos desconectados. A condição exata é (T-f+g) ser árvore se, e somente se, (g) cruzar o corte fundamental de (f) em (T). Portanto, os resultados numéricos históricos AH.472 devem ser lidos como censo de configurações candidatas; a interpretação de todas como trocas válidas está corrigida.