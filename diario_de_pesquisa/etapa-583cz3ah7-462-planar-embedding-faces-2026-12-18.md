# Etapa 583-CZ.3-AH.7.462 — faces e critério de planaridade por sistemas de rotação — 18/12/2026

**Branch:** `research/ah7-462-planar-embedding-faces`  
**Base:** `main` em `f41ed6db5c4a1ad3dd315d4bfb01298cd037fcc7`.

## Construção
A partir da ordem cíclica sigma e do emparelhamento alpha, fixamos phi=sigma o alpha. As órbitas de phi são os passeios de face do embedding celular associado. Para cada componente conexa, F é o número dessas órbitas e chi=V-E+F. O gênero é g=(2-chi)/2; planaridade do embedding equivale a g=0, isto é, chi=2.

## Verificação
O algoritmo valida a estrutura de darts, constrói os passeios de face, separa componentes conexas e calcula V,E,F,chi e gênero. As fixtures sintéticas cobrem uma aresta, um ciclo triangular, theta, K4 planar e uma roseta de gênero um como controle não planar.

## Resultado
**Demonstrado para os sistemas de rotação sintéticos:** os passeios de face e os gêneros calculados coincidem com os valores esperados; o teste distingue embeddings de gênero zero e um.

**Limites:** isto certifica o embedding determinado pela rotação fornecida, não a fidelidade de sua transcrição a uma imagem. Não há aplicação à figura G2 nesta etapa. Não é prova de isotopia de tangles nem de preservação de uma fronteira marcada.

## Artefatos
- `docs/planar-embedding-face-verifier-AH7-462.md`
- `data/planar_embedding_fixtures_AH7_462.json`
- `scripts/verify_planar_embedding_AH7_462.py`
- `scripts/tests/test_planar_embedding_AH7_462.py`
- workflow CI dedicado.
