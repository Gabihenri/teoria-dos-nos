# Etapa 583-CZ.3-AH.7.445 — reclassificação geométrica sob a árvore primária alternativa

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

Os padrões descritivos encontrados nas etapas AH.7.434–AH.7.443 dependem da escolha lexicográfica da árvore AH.421 ou permanecem quando a mesma coleção de resíduos é classificada relativamente à outra árvore geradora de custo primário mínimo?

## Motivação matemática

AH.7.419–AH.7.421 certificaram duas árvores com custo primário mínimo 15. A regra lexicográfica selecionou a árvore que contém a aresta (2,3), com escore secundário 124, contra 132 para a outra árvore. A seleção é única pelo segundo critério, mas as classes árvore–árvore, corda–árvore e corda–corda são relativas à árvore escolhida.

A AH.7.445 isola essa dependência classificatória: usa a árvore primária alternativa certificada em AH.420, sem alterar os valores de resíduos já calculados em AH.429.

## Método

1. Recuperar a árvore lexicográfica AH.421 e as duas minimizadoras primárias certificadas por AH.420.
2. Identificar a minimizadora não selecionada; exigir exatamente duas árvores primárias e uma alternativa.
3. Reclassificar cada par de arestas do mesmo censo AH.429 segundo a árvore alternativa, reconstruindo caminhos e ciclos fundamentais nessa árvore.
4. Particionar cada cenário em nenhum canal, apenas primário, apenas secundário ou ambos.
5. Calcular por classe geométrica o número de pares, cenários, incidências marginais, união residual e pares afetados.
6. Verificar conservação dos 153 pares e 578 cenários válidos.

## Limite interpretativo essencial

Esta etapa não recalcula o resultado lexicográfico das perturbações nem substitui a árvore AH.421 como solução selecionada pelo critério secundário. Ela apenas altera a referência usada para classificar geometricamente os pares. Assim, mede a sensibilidade das etiquetas geométricas à outra minimizadora primária; não testa causalidade, probabilidade, invariância topológica ou universalidade.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_445_alternative_mst_geometry.py`
- Testes: `scripts/tests/test_stage583cz3ah7_445_alternative_mst_geometry.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-445.yml`

## Estado

Implementação publicada. CI pendente. Nenhum resultado por classe será considerado homologado até o cálculo integral e os testes unitários passarem.

## Critério de conclusão

A etapa será homologada se:
- a árvore alternativa for exatamente a outra minimizadora primária certificada;
- a diferença simétrica entre as duas árvores tiver duas arestas;
- a classificação produzir uma partição de 153 pares;
- os estados dos canais conservarem todos os 578 cenários;
- os testes unitários verificarem reconstrução da árvore, geometria e partição de quatro estados.

## Escopo lógico

Censo finito e reclassificação determinística condicionados ao grafo ponderado de oito vértices e dezoito arestas. Não estabelece que padrões observados sejam invariantes sob qualquer árvore geradora, nem que sejam propriedades topológicas do enlace associado.
