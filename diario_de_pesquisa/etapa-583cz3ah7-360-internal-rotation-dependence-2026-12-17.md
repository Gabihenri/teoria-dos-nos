# Etapa 583-CZ.3-AH.7.360 — dependência da estrutura interna na planaridade

**Data:** 17/12/2026  
**Branch:** `main`.

## Pergunta
A ordem cíclica dos rótulos da interface e o grafo interno abstrato determinam a planaridade após colagem?

## Contraexemplo finito
Consideramos patches com:
- dois vértices internos (U,V);
- uma aresta interna (xy), com (x) incidente em (U) e (y) em (V);
- quatro darts de interface (a_0,a_1,a_2,a_3);
- a mesma ordem externa declarada ((a_0,a_1,a_2,a_3)).

Colamos cada patch ao mesmo disco de um vértice (D), com rotação ((d_0,d_1,d_2,d_3)), pela mesma bijeção (a_i\leftrightarrow d_i).

**Patch A:**
- rotação em (U): ((a_0,x,a_1));
- rotação em (V): ((a_2,y,a_3)).

O mapa final tem (V=3,E=5,C=1,F_{\partial}=4), portanto (χ=2) e (g=0).

**Patch B:**
- rotação em (U): ((a_0,a_1,x));
- rotação em (V): ((a_2,a_3,y)).

Com a mesma interface rotulada, o mesmo grafo interno abstrato e a mesma colagem, o mapa final tem (V=3,E=5,C=1,F_{\partial}=2), portanto (χ=0) e (g=1).

## Enumeração
Foram enumeradas as 216 combinações de partição dos quatro darts entre os dois vértices e ordens cíclicas locais (seis escolhas por vértice para cada partição):
- gênero 0: 36;
- gênero 1: 180.

O verificador recalcula α, σ, φ=σα, ciclos de face, componentes e gênero.

## Conclusão delimitada
A interface **rotulada externamente** e o grafo interno abstrato, sem as rotações locais completas, não bastam para determinar o gênero após esta colagem. A estrutura cíclica interna importa.

Cuidado terminológico: os quatro rótulos foram tratados como uma interface ordenada fornecida ao procedimento. Não afirmamos que essa lista seja, em geral, o ciclo de fronteira induzido pelo espessamento ribbon de cada patch. A construção é um contraexemplo no modelo de darts livres e colagem por arestas, não um teorema sobre superfícies com uma única componente de fronteira.

## Arquivos
- `scripts/verify_stage583cz3ah7_360_internal_rotation_dependence.py`
- `scripts/tests/test_stage583cz3ah7_360_internal_rotation_dependence.py`
- `.github/workflows/verify-stage583cz3ah7-360.yml`

**Estado:** CI pendente.
