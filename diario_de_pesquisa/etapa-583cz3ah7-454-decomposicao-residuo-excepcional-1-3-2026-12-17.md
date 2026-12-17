# Etapa 583-CZ.3-AH.7.454 — decomposição aritmética do resíduo excepcional (1,3)

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Motivação

A AH.453 localizou a única divergência cenário a cenário da correspondência com aresta companheira (1,3): chave assinada (-1,+1), com resíduo secundário -6 no par que contém (0,1) e +2 no par que contém (2,3). A etapa atual investiga de quais termos brutos da segunda diferença discreta esses valores resultam.

## Pergunta

Nos dois pares `{(0,1),(1,3)}` e `{(1,3),(2,3)}`, como se decompõe, em cada cenário assinado, o resíduo secundário
`valor_conjunto - valor_isolado_da_aresta_trocada - valor_isolado_da_companheira + valor_base`?

## Método

- Reutilizar os resultados brutos AH.428 e os resíduos derivados AH.429, sem alterar a definição.
- Selecionar somente os dois pares da correspondência excepcional (1,3).
- Alinhar os quatro cenários por identidade das arestas e seus sinais, sem depender da ordem de armazenamento.
- Associar cada perfil isolado à aresta correta por identidade, evitando confundir a primeira/segunda posição do registro.
- Reconstruir a segunda diferença por aritmética inteira e conferir cada resultado contra AH.429.
- Exigir quatro cenários por lado, alinhamento completo e uma única divergência na chave (-1,+1).

Arquivos:
- Verificador: `scripts/verify_stage583cz3ah7_454_exception_residual_decomposition.py`
- Testes: `scripts/tests/test_stage583cz3ah7_454_exception_residual_decomposition.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-454.yml`

## Escopo e limites

A decomposição é uma identidade aritmética exata dos termos registrados para uma correspondência finita. Ela pode localizar quais parcelas numéricas diferem, mas não identifica por si só mecanismo causal, interpretação topológica, nem lei estrutural universal. A conclusão dependerá da CI integral e ficará restrita ao censo AH.429, à bijeção AH.450 e às duas árvores examinadas.

## Resultado e homologação computacional

A execução integral AH.454 reconstruiu os quatro cenários assinados em cada lado e conferiu os resíduos com a definição de AH.429. Na chave excepcional (-1,+1), os termos são:

- Par com aresta (0,1): valor conjunto 122; valor isolado da aresta perturbada 127; valor isolado da companheira (1,3) 125; base 124. Portanto, `122 - 127 - 125 + 124 = -6`.
- Par com aresta (2,3): valor conjunto 122; valor isolado da aresta perturbada 119; valor isolado da companheira (1,3) 125; base 124. Portanto, `122 - 119 - 125 + 124 = +2`.

Os outros três cenários alinhados têm resíduos iguais entre os lados. A diferença excepcional de oito unidades decorre, aritmeticamente, da diferença entre os valores isolados 127 e 119 da aresta perturbada; os termos conjunto, companheira e base coincidem neste cenário. Isso identifica a parcela numérica divergente, sem estabelecer mecanismo causal.

**CI integral aprovada:** [run 50100370548](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50100370548), commit `9cca90a273a7e17f4a62aabf108bf9f87824251f`; cálculo principal e três testes unitários concluídos com sucesso. Uma execução posterior, acionada por atualização somente dos testes, permanece em andamento e será observada separadamente.

**Estado: homologada computacionalmente**, restrita aos registros AH.428/AH.429 e à correspondência finita AH.450 com companheira (1,3). Não demonstra causalidade, propriedade topológica geral nem invariância universal.

## Ajuste de desempenho durante a validação

A auditoria do fluxo identificou que a primeira implementação chamava `AH428.verify()` e, em seguida, `AH429.verify()`; este último recalcula AH.428 internamente. Para evitar a duplicação integral do cálculo, a versão seguinte reutiliza uma única saída de AH.428 e aplica a função aritmética comum `AH429.interaction_residual` aos mesmos termos brutos. A igualdade reconstruída continua sendo conferida cenário a cenário. A workflow recebeu grupo de concorrência para cancelar execuções superadas em atualizações futuras. Execuções anteriores já iniciadas podem terminar independentemente; a homologação será atribuída somente à CI da versão final otimizada.
