# Etapa 583-CZ.3-AH.7.392 — mudança explícita de base por árvores geradoras

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta

As bases livres associadas a árvores geradoras distintas do mesmo 1-esqueleto podem ser relacionadas por uma transformação explícita de Nielsen?

## Construção

No quociente CW da fixture de quatro pares de calças da AH.386:
1. construir duas árvores geradoras determinísticas do mesmo grafo 1-dimensional, usando ordenações opostas das arestas;
2. associar a cada aresta fora da árvore o laço baseado que percorre o caminho na árvore até uma extremidade, atravessa a aresta e retorna pela árvore;
3. ler cada laço da primeira base na segunda base, omitindo arestas da árvore de destino e convertendo arestas não pertencentes à árvore em letras com sinal;
4. repetir no sentido inverso;
5. verificar por redução livre que as duas substituições compostas fixam cada gerador.

## Arquivos

- `scripts/verify_stage583cz3ah7_392_spanning_tree_nielsen_basis.py`
- `scripts/tests/test_stage583cz3ah7_392_spanning_tree_nielsen_basis.py`
- `.github/workflows/verify-stage583cz3ah7-392.yml`

## Certificado e alcance

A mudança de árvore geradora é uma construção topológica padrão: as duas famílias de laços fundamentais representam bases do grupo livre (pi_1) do mesmo grafo conectado. O verificador produz as palavras explícitas das duas substituições e confere ambas as composições em todos os geradores, por redução livre exata.

Esta etapa trata especificamente duas árvores geradoras do 1-esqueleto do quociente CW AH.386. Ela não afirma que a base obtida diretamente da apresentação algébrica do grafo de espaços AH.386 já foi identificada com uma dessas bases celulares; essa ponte exigiria transportar os caminhos de base e as palavras dos mapas de fronteira.

## Estado

A homologação depende da execução da CI. Até a conclusão dos testes, manter a etapa em validação.
