# Etapa 583-CZ.3-AH.7.397 — transportes locais explícitos de Nielsen

**Data:** 17/12/2026  
**Branch:** `main`  
**Etapa anterior:** AH.7.396

## Objetivo

Construir mapas explícitos entre as bases livres do 1-esqueleto de cada uma das quatro superfícies-vértice, determinadas pelas duas árvores geradoras locais da AH.396, e verificar as composições inversas, os laços de colagem celular e as inclusões das componentes de fronteira.

## Construção

Para uma superfície celular (X), uma árvore geradora (T) fornece uma base do grupo livre do 1-esqueleto: cada aresta fora de (T) determina o laço baseado no vértice-raiz, seguindo o caminho em (T) até a origem da aresta, atravessando-a e retornando por (T).

Dadas duas árvores (T_A,T_B), cada gerador de (T_A) foi reescrito como palavra na base de (T_B), substituindo cada aresta do laço por sua letra correspondente em (T_B), ou pela identidade quando a aresta pertence a (T_B). O mapa inverso foi construído simetricamente.

Para comparar os laços de anexação e de fronteira como laços efetivamente baseados, foi fixado o mesmo caminho geométrico do vértice-raiz até o ponto inicial de cada ciclo nos dois cálculos. Assim, a comparação não depende de conectores diferentes escolhidos pelas duas árvores.

## Resultados

Nas quatro superfícies trianguladas de pares de calças:
- 29 geradores livres do 1-esqueleto por superfície;
- 29 imagens no mapa direto e 29 no inverso por superfície;
- 116 imagens de geradores em cada direção no conjunto das quatro superfícies;
- ambas as composições reduzem livremente à identidade em todos os geradores;
- 108 laços de fronteira de 2-células (27 por superfície) transportados exatamente;
- 12 inclusões de componentes de fronteira (3 por superfície) transportadas exatamente.

Portanto, as mudanças de árvores fornecem isomorfismos explícitos dos grupos livres dos 1-esqueletos. Os mapas transportam os laços de anexação das 2-células e os ciclos de fronteira, logo preservam as relações celulares e induzem isomorfismos nas apresentações dos grupos fundamentais das superfícies.

## Precisão do alcance

Os mapas de Nielsen explícitos são construídos no grupo livre do 1-esqueleto, de posto 29 por superfície. Não se afirma que a apresentação final do grupo fundamental do par de calças tenha 29 geradores livres: as 27 relações de faces são essenciais e reduzem o grupo fundamental ao posto 2. O resultado mostra que as mudanças de base no 1-esqueleto são compatíveis, palavra por palavra, com essas relações e com as três inclusões de fronteira.

A etapa cobre as duas árvores determinísticas escolhidas para cada uma das quatro superfícies específicas da fixture AH.386; não enumera todas as árvores geradoras possíveis.

## Arquivos

- `scripts/verify_stage583cz3ah7_397_local_nielsen_transports.py`
- `scripts/tests/test_stage583cz3ah7_397_local_nielsen_transports.py`
- `.github/workflows/verify-stage583cz3ah7-397.yml`

## Histórico de validação

A primeira execução revelou uma falha na comparação dos laços de faces: os caminhos conectores usados eram diferentes nas duas bases, produzindo laços conjugados em vez de laços baseados idênticos. O verificador foi corrigido para manter um conector geométrico comum e a execução subsequente passou integralmente. A falha inicial não foi ocultada; a comparação corrigida é a que sustenta a homologação.

[CI AH.397 — execução final 50062516515](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50062516515): sucesso, verificador principal e quatro testes aprovados.

**Conclusão:** AH.397 homologada para as quatro superfícies da fixture AH.386 e para o par de árvores geradoras locais enumerado em cada uma.
