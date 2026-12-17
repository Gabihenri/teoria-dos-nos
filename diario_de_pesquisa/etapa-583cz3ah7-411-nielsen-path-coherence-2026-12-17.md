# Etapa 583-CZ.3-AH.7.411 — coerência de caminhos Nielsen compostos

**Data:** 17/12/2026  
**Pré-requisito:** AH.7.410 homologada (CI 50067178355).

## Pergunta

Quando há mais de uma rota dirigida no grafo finito de transições entre árvores, as sequências Nielsen compostas pelas rotas diferentes chegam exatamente à mesma tupla de palavras livres?

## Método

- Recuperar as 18 arestas dirigidas e os certificados da AH.410.
- Enumerar todos os caminhos dirigidos do grafo.
- Em cada aresta, exigir que a tupla corrente seja exatamente a tupla candidata de origem.
- Aplicar a sequência Nielsen certificada e exigir igualdade reduzida exata com a tupla-alvo.
- Agrupar caminhos por par origem-destino e comparar as tuplas finais.

O teste não compara apenas abelianizações: compara palavras livres reduzidas.

## Arquivos

- `scripts/verify_stage583cz3ah7_411_nielsen_path_coherence.py`
- `scripts/tests/test_stage583cz3ah7_411_nielsen_path_coherence.py`
- `.github/workflows/verify-stage583cz3ah7-411.yml`

Resultado e CI aguardando execução.

## Correção metodológica após a primeira execução

A primeira versão tentou compor diretamente o certificado AH.410 de uma aresta com o certificado da aresta seguinte. A CI identificou corretamente uma incompatibilidade na junção: o ponto inicial do certificado AH.410 é a tupla candidata intermediária construída pela fatoração matricial da AH.406, e não a tupla canônica da árvore de origem. Portanto, o certificado AH.410 isolado não é, por si só, um mapa entre bases canônicas de árvores consecutivas.

A versão corrigida inclui explicitamente, antes do certificado AH.410, o levantamento Nielsen da fatoração de (GL(5,\\mathbb Z)) já definido pela AH.406. A sequência completa passa a ser:
1. tupla canônica da árvore de origem;
2. levantamento Nielsen das operações de redução matricial, reproduzindo a tupla candidata AH.406;
3. certificado AH.410 da candidata à tupla canônica da árvore-alvo.

Somente esses mapas completos origem-canônica → alvo-canônico são então compostos ao longo do grafo. Essa distinção é essencial para que o teste de coerência tenha domínio e contradomínio compatíveis.

## Situação de validação

A execução inicial `50067495885` falhou corretamente ao detectar incompatibilidade entre a tupla candidata intermediária e a base canônica da árvore seguinte. A implementação foi então corrigida para incluir, em cada aresta, o levantamento Nielsen da fatoração matricial AH.406 antes do certificado AH.410. Também foram normalizadas as chaves das árvores e incluída uma verificação explícita da orientação acíclica dos índices.

A versão corrigida está no branch `main`, mas **ainda não há execução de CI confirmada para esse código corrigido**. Portanto, nenhuma conclusão de coerência de caminhos é homologada nesta etapa. A primeira falha permanece registrada como evidência de que a composição ingênua não era válida.

## Auditoria adicional da implementação corrigida

A execução consolidada posterior revelou um defeito de integração no verificador: a implementação consultava `candidate_words` dentro dos registros de transição da AH.404, mas esse campo pertence aos registros produzidos pela AH.406. A fonte foi corrigida para construir `candidate_by_pair` diretamente de `AH406.verify()["transitions"]`, e a comparação também exige que a tupla-alvo da AH.406 coincida com a base canônica da árvore-alvo. O resultado exporta agora os 18 mapas completos (`edge_maps`) para replay nos ciclos.

A correção foi publicada no branch `main`. O teste adicional exige 18 mapas, cinco palavras por tupla e correspondência entre comprimento declarado e caminho. **A CI da versão corrigida ainda não foi confirmada**; não há homologação da AH.411.

## Resultado homologado

A validação consolidada `50068793624` executou com sucesso:
- Mapas canônicos completos: **18/18**.
- Arestas verificadas por replay: 18.
- Caminhos dirigidos compostos examinados: **82**.
- Pares origem-destino alcançados: 25.
- Pares com múltiplas rotas: 15.
- Todas as rotas com mesmos extremos produziram exatamente a mesma tupla canônica reduzida: **sim**.
- Maior rota: 6 arestas.
- Testes automatizados do conjunto AH.411/AH.413: **5 passed**.

**Conclusão:** a coerência combinatória das composições no DAG orientado foi verificada para os 82 caminhos examinados. Em cada transição, o levantamento AH.406 seguido do certificado AH.410 reproduz a base canônica da árvore de destino. O resultado é finito e restrito ao grafo estudado.

A revalidação posterior `50069079814`, já com cache de execução por módulo nos testes, também concluiu com sucesso: verificador AH.411 aprovado e conjunto de testes aprovado. A otimização reduziu recálculos redundantes sem alterar os critérios matemáticos.
