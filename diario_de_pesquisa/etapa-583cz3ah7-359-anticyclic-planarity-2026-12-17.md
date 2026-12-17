# Etapa 583-CZ.3-AH.7.359 — critério anticíclíco de planaridade

**Data:** 17/12/2026  
**Branch:** `main`.

## Modelo
Duas patches têm um vértice cada, com rotações cíclicas fixas de ordem (n), e todos os (n) darts de uma patch são emparelhados bijetivamente aos (n) darts da outra. A bijeção é uma permutação π de (ℤ/nℤ). As arestas ligam os vértices, logo (V=2), (E=n), (C=1).

## Redução dos ciclos de face
Se α emparelha (l_i) a (r_{π(i)}) e σ avança um passo em cada rotação cíclica, φ=σα alterna darts esquerdos e direitos. Ao restringir φ² aos darts esquerdos, obtemos a permutação:
[
T(i)=π^{-1}(π(i)+1)+1 pmod n.
]
Cada ciclo de φ corresponde a exatamente um ciclo de (T). Portanto (F_{∂}=c(T)), o número de ciclos de (T).

A fórmula de Euler para a superfície orientável conectada é:
[
2-2g=V-E+F_{∂}=2-n+c(T).
]
Assim (g=0) se, e somente se, (c(T)=n). Uma permutação de (n) elementos tem (n) ciclos se, e somente se, é a identidade. Logo (T(i)=i), equivalente a:
[
π^{-1}(π(i)+1)=i-1
quadLongleftrightarrowquad
π(i-1)=π(i)+1
quadLongleftrightarrowquad
π(i)=k-i pmod n
]
para alguma constante (k).

## Teorema (classe específica)
Para duas patches de um vértice com rotações cíclicas de comprimento (n), ligadas por uma bijeção total dos darts, a colagem é planar se, e somente se, a bijeção é anticíclíca: (π(i)=k-ipmod n).

A prova decorre diretamente da contagem dos ciclos da permutação (T), não apenas da enumeração computacional.

## Verificação computacional
Enumeração de todas as permutações para (n=2,…,7):
| n | bijeções | planares |
|---:|---:|---:|
| 2 | 2 | 2 |
| 3 | 6 | 3 |
| 4 | 24 | 4 |
| 5 | 120 | 5 |
| 6 | 720 | 6 |
| 7 | 5040 | 7 |

As contagens concordam com o teorema. Para (n=4), recuperamos exatamente as quatro bijeções planares da AH.7.358.

## Limites
O teorema é geral em (n), mas apenas para duas patches com um vértice cada e rotação cíclica única, com todos os darts emparelhados entre as patches. Não cobre patches com vários vértices, fronteiras com subdivisões, colagens parciais ou operações de corte e colagem em diagramas arbitrários de nós. O critério não é ainda uma classificação de movimentos de Reidemeister.

## Arquivos
- `scripts/verify_stage583cz3ah7_359_anticyclic_planarity.py`
- `scripts/tests/test_stage583cz3ah7_359_anticyclic_planarity.py`
- `.github/workflows/verify-stage583cz3ah7-359.yml`

**Estado:** CI pendente.
