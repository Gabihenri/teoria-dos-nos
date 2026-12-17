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


## Resultado homologado

A CI final [50058145255](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50058145255) foi concluída com sucesso: verificador e quatro testes aprovados.

### Decomposições tree-cotree

O quociente CW tem (V=53), (E=165) e (F=108). Cada decomposição usa uma árvore primal com 52 arestas e uma árvore dual relativa à face exterior com 108 arestas. Restam

\[
E-(V-1)-F=165-52-108=5
\]

geradores livres em cada base. As duas árvores primais diferem em 88 arestas.

Bases residuais, identificadas pelas arestas do quociente:

- Base A: `[(0,P0_e26),(0,P0_e39),(1,P1_e40),(2,P2_e21),(3,P3_e21)]`.
- Base B: `[(0,P0_e12),(0,P0_e13),(0,P0_e25),(1,P1_e30),(2,P2_e12)]`.

### Transformações explícitas

Convenção: uma palavra `[2,-1]` significa (b_2a_1^{-1}), com os índices correspondendo à ordem das bases acima.

Mapa A → B:

- (a_1\mapsto b_3b_4b_1^{-1}b_2b_3^{-1})
- (a_2\mapsto b_3b_2^{-1}b_5^{-1}b_2b_3^{-1})
- (a_3\mapsto b_3b_1^{-1}b_2b_3^{-1})
- (a_4\mapsto b_3b_2^{-1}b_1b_5^{-1}b_2b_3^{-1})
- (a_5\mapsto b_3^{-1})

Mapa B → A:

- (b_1\mapsto a_5a_3a_4a_2^{-1}a_3^{-1}a_5^{-1})
- (b_2\mapsto a_5a_3a_4a_2^{-1}a_5^{-1})
- (b_3\mapsto a_5^{-1})
- (b_4\mapsto a_5a_1a_3^{-1}a_5^{-1})
- (b_5\mapsto a_5a_3a_4a_2^{-1}a_4^{-1}a_3^{-1}a_5^{-1})

O verificador aplica as duas substituições compostas aos cinco geradores em cada direção e reduz livremente. Todas as dez verificações resultam no gerador original. Isso é um certificado explícito de que as duas bases livres são relacionadas por um isomorfismo de grupos livres, isto é, por uma sequência de movimentos de Nielsen.

### Limites

O certificado relaciona as duas bases celulares tree-cotree do mesmo quociente CW AH.386. Ainda não identifica diretamente a base específica da apresentação algébrica de grafo de espaços AH.386 com uma dessas duas bases celulares. A ponte exige explicitar os caminhos de base e a tradução dos laços de fronteira dos espaços-vértice.

### Histórico de correções de CI

As primeiras execuções revelaram, sucessivamente: (i) a necessidade de subtrair também o número de 2-células no posto; (ii) a inicialização do vértice exterior no grafo dual; (iii) a expansão recursiva das arestas da árvore dual durante o colapso das faces; e (iv) a correção do teste de posto para (E-V+1-F). Todas foram corrigidas. A execução final 50058145255 passou integralmente.

## Conclusão

**Demonstrado computacionalmente com certificado exato:** as duas bases celulares construídas a partir das decomposições tree-cotree são mutuamente Nielsen-equivalentes no quociente CW da fixture AH.386. O resultado não é extrapolado para bases algébricas de outras apresentações nem para complexos arbitrários sem as hipóteses de superfície e fronteira usadas na construção.
