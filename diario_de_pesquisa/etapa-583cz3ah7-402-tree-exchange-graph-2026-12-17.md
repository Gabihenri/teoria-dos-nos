# Etapa 583-CZ.3-AH.7.402 — grafo de trocas das árvores geradoras

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`  
**Dependência:** AH.386 e enumeração AH.401

## Pergunta

Como relacionar sistematicamente as oito escolhas de árvore geradora do grafo de colagens AH.386, antes de construir mudanças de base de Nielsen entre as apresentações correspondentes?

## Construção

Enumeramos as árvores geradoras do multigrafo de colagens com quatro vértices e cinco arestas. Duas árvores são adjacentes quando uma pode ser obtida da outra removendo exatamente uma aresta e inserindo exatamente uma aresta.

O verificador constrói o grafo de trocas, testa conectividade, graus, distâncias a partir da árvore canônica e diâmetro.

## Resultado combinatório

Para o fixture AH.386, o resultado esperado é:
- oito árvores geradoras;
- dezoito trocas elementares não orientadas;
- sequência de graus (4, 4, 4, 4, 5, 5, 5, 5);
- grafo de trocas conexo;
- diâmetro dois.

Esses números são propriedades do multigrafo finito específico, não um teorema sobre todos os grafos de colagens.

## Consequência para a etapa seguinte

A conectividade mostra que basta estudar trocas elementares de árvore para conectar qualquer escolha à árvore canônica. A etapa não fornece ainda as palavras de Nielsen induzidas em geradores de grupos, nem inversas explícitas para os mapas AH.401. Essa distinção é mantida: conectividade combinatória não implica, sozinha, um certificado algébrico.

## Arquivos

- `scripts/verify_stage583cz3ah7_402_tree_exchange_graph.py`
- `scripts/tests/test_stage583cz3ah7_402_tree_exchange_graph.py`
- `.github/workflows/verify-stage583cz3ah7-402.yml`

## CI

A homologação depende da execução do workflow AH.402. A AH.401 permanece com CI pendente após o erro de integração documentado na etapa anterior.

**Status:** aguardando CI; resultado matemático limitado ao fixture AH.386.
