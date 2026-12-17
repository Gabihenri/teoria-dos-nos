# Etapa 583-CZ.3-AH.7.407 — busca limitada de caminhos explícitos de Nielsen

**Data:** 17/12/2026  
**Base:** AH.401–AH.406

## Objetivo

Investigar se as 16 discrepâncias de palavras observadas na AH.406 podem ser corrigidas por sequências alternativas de movimentos de Nielsen, sem depender exclusivamente do levantamento induzido pela fatoração em GL(5,Z).

## Busca

Para cada transição, o algoritmo parte da tupla candidata AH.406 e da tupla geométrica-alvo AH.401. Executa busca bidirecional até profundidade 2 em cada lado, usando apenas operações elementares de Nielsen:
- inversão de um gerador;
- permutação de dois geradores;
- multiplicação à esquerda ou à direita de um gerador por outro gerador ou seu inverso.

A busca utiliza redução livre de palavras, armazena os estados visitados e, quando encontra interseção entre as bolas, reconstrói a sequência explícita. Cada sequência encontrada é reaplicada para validar igualdade literal das cinco palavras reduzidas.

## Critério

Uma sequência encontrada é um certificado finito e verificável de equivalência por Nielsen para aquela transição. A ausência de caminho até profundidade total 4 é somente um resultado negativo limitado; não prova não-equivalência.

## Arquivos

- `scripts/verify_stage583cz3ah7_407_bounded_nielsen_search.py`
- `scripts/tests/test_stage583cz3ah7_407_bounded_nielsen_search.py`
- `.github/workflows/verify-stage583cz3ah7-407.yml`

CI aguardando execução. Nenhum resultado numérico é antecipado neste registro.

## Resultado da primeira execução

Workflow `50066470790`:
- O verificador principal executou com sucesso.
- A busca encontrou caminhos em **16 das 18 transições**.
- As duas transições sem caminho no limite foram `1 → 5` e `5 → 6` (índices das árvores no grafo AH.402).
- Foram explorados 130.936 estados somados nas buscas das 18 transições.
- Os caminhos encontrados têm comprimento entre 0 e 4 e foram reaplicados nas tuplas para confirmar igualdade literal.
- Os dois casos sem caminho não são provas de não-equivalência.

A etapa de testes falhou inicialmente por uma expectativa incorreta no teste de identidade: a rotina explorava a bola de busca mesmo quando origem e destino eram idênticos. O código foi otimizado para reconhecer a identidade antes da expansão. A correção é técnica e não altera os caminhos encontrados nas demais transições.

**CI da correção:** nova execução disparada pelo commit `f4e13e04e4040f9eb9eed7b4024a18c9fd03298d`; resultado final ainda pendente.
