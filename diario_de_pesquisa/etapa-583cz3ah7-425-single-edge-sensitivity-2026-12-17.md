# Etapa 583-CZ.3-AH.7.425 — sensibilidade a perturbações unitárias de arestas

**Data:** 17/12/2026  
**Pré-requisitos:** AH.7.419–421 e AH.7.424.

## Pergunta

A MST primária e a seleção secundária lexicográfica são estáveis quando o peso de uma única aresta do grafo de trocas é alterado discretamente?

## Método

- Partir dos 18 pesos Nielsen certificados.
- Alterar, uma aresta por vez, seu peso em -1 e +1: 36 cenários.
- Em cada cenário, enumerar exaustivamente todos os subconjuntos de sete arestas e reter as árvores geradoras.
- Determinar todas as MSTs primárias.
- Para cada MST, recalcular o escore agregado dos onze ciclos fundamentais.
- Registrar o número de minimizadores primários e secundários, os valores ótimos e se a árvore selecionada na AH.421 permanece selecionada.

## Critério de aprovação

- 36 cenários concluídos.
- Cada cenário tem ao menos uma árvore geradora e uma solução lexicográfica válida.
- O cenário-base reproduz custo primário 15, duas MSTs e escore secundário mínimo 124, único.

## Limites

Perturbações discretas unitárias de uma única aresta não determinam um raio contínuo de robustez e não testam perturbações simultâneas arbitrárias. Os pesos são comprimentos dos certificados Nielsen existentes. Conclusões limitadas ao grafo ponderado finito, sem extrapolação a invariantes topológicos ou a todo Aut(F5).

## Arquivos

- `scripts/verify_stage583cz3ah7_425_single_edge_sensitivity.py`
- `scripts/tests/test_stage583cz3ah7_425_single_edge_sensitivity.py`
- `.github/workflows/verify-stage583cz3ah7-425.yml`

Resultado aguardando CI.

## Correção metodológica após a primeira execução

A primeira execução identificou que reduzir em uma unidade uma aresta de peso 1 produziria peso zero, fora do domínio positivo definido para os comprimentos dos transportes Nielsen. O verificador foi corrigido para **excluir explicitamente** esses decrementos inválidos, registrando cada exclusão, e executar apenas cenários que preservam pesos estritamente positivos. O total passa a ser 36 menos o número de arestas de peso 1. Os aumentos +1 continuam válidos para todas as 18 arestas.

A CI anterior falhou corretamente ao detectar essa condição de domínio; a falha não é resultado científico sobre a estabilidade da árvore. Nova execução pendente.
