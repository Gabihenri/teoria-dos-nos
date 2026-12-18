# Etapa 583-CZ.3-AH.7.461 — verificador de sistemas de rotação ribbon — 18/12/2026

**Branch:** `research/ah7-461-ribbon-rotation-verifier`  
**Base:** `main` em `f41ed6db5c4a1ad3dd315d4bfb01298cd037fcc7`.

## Definição
Um sistema de rotação especifica a ordem cíclica dos darts incidentes em cada vértice e uma involução alpha que emparelha os darts de cada aresta. Definimos sigma como sucessor cíclico no vértice e fixamos phi = sigma o alpha. Os ciclos de phi são os ciclos de fronteira do espessamento ribbon orientado.

Para cada componente conexa, com V vértices, E arestas e b ciclos de fronteira, o espessamento tem Euler característica chi=V-E e gênero g=(2-b-chi)/2. O código rejeita emparelhamentos incompletos, darts duplicados, referências desconhecidas e dados de Euler incompatíveis.

## Fixtures e testes
Foram criadas três fixtures estritamente sintéticas: uma aresta (disco), um grafo theta planar e uma rosa de dois laços com gênero um. Oito testes cobrem os resultados esperados e entradas inválidas. Nenhuma fixture deriva da figura G2.

## Resultado
**Demonstrado computacionalmente para as fixtures:** a implementação extrai ciclos de fronteira e recupera os gêneros esperados sob a convenção declarada phi=sigma o alpha.

**Não demonstrado:** correspondência com a figura do artigo; reconstrução do diagrama G2; isotopia de tangles; validade de qualquer transcrição externa. O verificador assume uma rotação ribbon já fornecida e não prova que ela foi lida corretamente de uma fonte.

## Artefatos
- `docs/ribbon-rotation-verifier-AH7-461.md`
- `data/ribbon_rotation_fixtures_AH7_461.json`
- `scripts/verify_ribbon_rotation_AH7_461.py`
- `scripts/tests/test_ribbon_rotation_AH7_461.py`
- workflow CI dedicado.
