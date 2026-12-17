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
