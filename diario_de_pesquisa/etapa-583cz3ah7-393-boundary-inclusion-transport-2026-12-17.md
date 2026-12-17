# Etapa 583-CZ.3-AH.7.393 — transporte das inclusões de fronteira

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta

As cinco relações de identificação de circunferências de fronteira usadas na apresentação algébrica do grafo de quatro pares de calças (AH.386) coincidem, após transporte ao mesmo ponto-base, com as relações geométricas no quociente CW?

## Método

1. Reconstruir a proveniência de cada aresta e vértice do quociente, preservando a orientação relativa de cada aresta marcada `(vértice, aresta)`.
2. Escolher uma árvore primal do 1-esqueleto do quociente e uma árvore dual relativa à face exterior.
3. Colapsar as arestas da árvore primal e eliminar recursivamente as arestas da árvore dual pelas relações das faces, obtendo uma base celular livre.
4. Para cada lado de cada colagem, transportar o laço de fronteira ao ponto-base global pelo caminho da árvore primal.
5. Comparar as palavras reduzidas na base tree-cotree, levando em conta o grau (+1 ou -1) da identificação de fronteira.

## Arquivos

- `scripts/verify_stage583cz3ah7_393_boundary_inclusion_transport.py`
- `scripts/tests/test_stage583cz3ah7_393_boundary_inclusion_transport.py`
- `.github/workflows/verify-stage583cz3ah7-393.yml`

## Alcance

O certificado verifica as cinco inclusões de subgrupos de fronteira no quociente celular específico da AH.386, com transporte ao mesmo ponto-base e redução exata na base tree-cotree. Isso estabelece a compatibilidade das relações de fronteira entre a descrição por espaços-vértice e a geometria do quociente.

Ainda não é um isomorfismo completo, gerador por gerador, entre a apresentação de grafo de espaços e a apresentação celular. A etapa seguinte deverá transportar explicitamente os geradores internos dos quatro espaços-vértice e as duas letras estáveis, e então verificar todas as relações da apresentação algébrica.

## Estado

A homologação depende da execução da CI.
