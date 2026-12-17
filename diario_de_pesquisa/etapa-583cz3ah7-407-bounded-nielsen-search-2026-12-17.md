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
