# Etapa 583-CZ.3-AH.7.401 — mapas geométricos para todas as árvores do grafo de colagens

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`  
**Base:** AH.386, AH.394–AH.400

## Pergunta

A construção geométrica do mapa da apresentação do grafo de espaços para o grupo fundamental celular pode ser refeita para cada uma das oito árvores geradoras do grafo de colagens AH.386, e não apenas para a árvore canônica?

## Método

Reutilizamos a construção de caminhos conectores, inclusões de fronteira e imagens de geradores de AH.394, agora parametrizada pela árvore maximal do grafo de colagens. As árvores locais das quatro superfícies permanecem canônicas; assim, isolamos a mudança da árvore global e não misturamos duas mudanças de base.

Para cada árvore:
1. construímos a apresentação com 118 geradores e 113 relatores;
2. construímos as imagens geométricas dos 118 geradores na base celular tree-cotree;
3. verificamos individualmente que os 113 relatores mapeiam à palavra identidade;
4. aplicamos as 113 eliminações unitárias de Tietze;
5. dobramos o grafo de Stallings das imagens dos cinco geradores sobreviventes e exigimos a rosa completa de posto 5.

## Resultado a ser homologado

A etapa é considerada aprovada somente se as oito árvores forem enumeradas e todos os testes acima passarem. A sobrejetividade entre grupos livres de posto finito 5 implica isomorfismo pela propriedade de Hopf. Isso fornece mapas geométricos e uma prova de isomorfismo para cada árvore, sem afirmar que as palavras sobreviventes são iguais entre árvores.

## Limites

As árvores locais das superfícies-vértice continuam fixas nas escolhas canônicas. A etapa não constrói ainda inversas explícitas de Nielsen para as sete árvores globais não canônicas. O certificado bilateral explícito AH.394 permanece válido para a árvore canônica. Não há generalização automática para grafos de espaços arbitrários.

## Arquivos

- `scripts/verify_stage583cz3ah7_401_all_graph_tree_maps.py`
- `scripts/tests/test_stage583cz3ah7_401_all_graph_tree_maps.py`
- `.github/workflows/verify-stage583cz3ah7-401.yml`

## CI

A primeira execução encontrou um erro de integração no nome da saída da decomposição tree-cotree (`edge_images`); o script foi corrigido para obter a base pelo construtor AH.392, sem alterar a construção matemática. A homologação depende de nova execução do workflow AH.401. CI não substitui a demonstração matemática; certifica a execução reproduzível das verificações especificadas.

**Status:** aguardando revalidação CI.
