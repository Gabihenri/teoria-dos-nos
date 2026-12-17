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


## Otimização da validação — 17/12/2026

A primeira execução permaneceu sem atualização por vários minutos durante a reconstrução das árvores. A auditoria do fluxo identificou recomputações redundantes de AH.420/AH.421: o seletor AH.421 invoca AH.420, e a busca da árvore alternativa voltava a invocar ambos; os testes repetiam a mesma reconstrução em diferentes casos.

Foi aplicada memoização em processo ao verificador AH.420 e ao seletor AH.421, compartilhando a instância AH.420 usada pelo AH.421. Isso reutiliza os mesmos perfis certificados durante a verificação integral e os testes, sem alterar dados, critérios, classificações ou asserções científicas. O limite do job foi reduzido de 61 para 20 minutos para impedir espera excessiva sem diagnóstico.

Commits de implementação: `7f875d47a93d4a0d94b3c3232cefe4abd78aad25` (memoização) e `46aa731d1292285872bd2e94adb61ed1d8337b5c` (limite de execução).

A execução original `50087993727` avançou do cálculo integral para os testes unitários; duas execuções com a otimização foram iniciadas pelos commits subsequentes (`50088660958` e `50088668252`). Nenhuma delas está homologada neste registro. O resultado científico permanece pendente até a conclusão integral e aprovação dos testes.


## Otimização adicional da cadeia de dependências — 17/12/2026

A inspeção estática da cadeia AH.445 → AH.429 → AH.428 → AH.427/AH.425 revelou que os módulos eram carregados em instâncias independentes. Assim, AH.420, AH.421 e os censos de perturbações podiam ser recalculados por caminhos transitivos distintos dentro do mesmo processo.

A implementação AH.445 agora compartilha explicitamente as instâncias AH.420/AH.421 e injeta AH.425 compartilhada na AH.427 utilizada pela AH.428. Também aplica memoização aos resultados determinísticos de AH.425, AH.427, AH.428 e AH.429, além das verificações AH.420/AH.421 já memoizadas. O objetivo é evitar duplicação de cálculos idênticos sem alterar algoritmos, dados de entrada, critérios lexicográficos, resíduos ou regras de classificação.

Commit: `568a7fb5c899118d861958681eafd75f3b677de0`.

Esta alteração ainda precisa de validação integral pela CI. Não constitui, por si só, evidência de aceleração suficiente nem homologação dos resultados AH.445.
