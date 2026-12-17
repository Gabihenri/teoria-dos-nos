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


## Resultado homologado

A CI [50058716286](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50058716286) passou: verificador executado e três testes aprovados.

O quociente confirmado é orientável de gênero 2, com 53 vértices, 165 arestas, 108 faces e posto celular livre 5. As cinco identificações de fronteira foram verificadas, com palavras baseadas na base celular tree-cotree:

| Colagem | Espaços-vértice | Grau | Palavra comum |
|---:|---|---:|---|
| 0 | 0–1 | +1 | \(a_1^{-1}\) |
| 1 | 1–2 | +1 | \(a_3^{-1}\) |
| 2 | 2–0 | +1 | \(a_2^{-1}\) |
| 3 | 0–3 | +1 | \(a_1a_2^{-1}\) |
| 4 | 1–3 | +1 | \(a_1a_3^{-1}\) |

Os símbolos (a_1,a_2,a_3) aqui são apenas os índices da base celular retornada pelo verificador; os outros dois geradores não aparecem nas palavras de fronteira. Em cada colagem, os laços dos dois lados, transportados ao mesmo ponto-base global, coincidiram após a eliminação das árvores primal e dual.

A primeira execução falhou por um argumento de proveniência de vértice omitido no lado direito; a correção foi feita e a execução seguinte passou integralmente. A verificação é específica à fixture AH.386.

**Conclusão:** compatibilidade das cinco inclusões de fronteira demonstrada computacionalmente. A identificação integral dos geradores internos dos quatro espaços-vértice e das duas letras estáveis com a base celular permanece como próximo problema.
