# Etapa 583-CZ.3-AH.7.371 — adaptador CW da fronteira ribbon

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Questão

É possível extrair dos dados de uma patch ribbon ((D,\alpha,\sigma)) uma interface CW combinatória para cada componente de fronteira, sem inventar a decomposição celular do interior?

## Convenções

A patch é dada por:
- conjunto finito de darts (D);
- involução fixa-livre (alpha), que emparelha os darts de cada banda;
- permutação (sigma), cujos ciclos são as rotações dos vértices.

Adota-se (phi=\sigma\circ\alpha). Os ciclos de (phi) percorrem as componentes da fronteira da superfície ribbon espessada.

## Construção

Para cada ciclo orientado
[
C=(d_0,d_1,\ldots,d_{k-1}),qquad \phi(d_i)=d_{i+1\pmod{k}},
]
define-se um círculo CW abstrato:
- uma 1-célula (e_i) identificada com a ocorrência do dart (d_i);
- uma 0-célula (v_i) no canto entre (d_{i-1}) e (d_i);
- incidências (e_i:v_i\to v_{i+1}).

Logo (V_C=E_C=k) e (chi(C)=0). Como os ciclos de uma permutação particionam (D), cada dart aparece em exatamente uma componente de fronteira e nenhuma ocorrência é duplicada.

Para duas componentes de mesmo comprimento, a colagem reversora com deslocamento (s) emparelha a aresta (i) da primeira com a aresta (j=(s-i)\bmod k) da segunda. As extremidades são identificadas em ordem inversa: cauda com cabeça e cabeça com cauda. O código verifica que o pareamento é bijetivo e exige subdivisões iguais.

## Implementação

- `scripts/verify_stage583cz3ah7_371_ribbon_boundary_cw_adapter.py`
- `scripts/tests/test_stage583cz3ah7_371_ribbon_boundary_cw_adapter.py`
- `.github/workflows/verify-stage583cz3ah7-371.yml`

O adaptador valida (alpha), (sigma), a partição dos darts, calcula (phi), extrai seus ciclos e produz vértices/células de bordo com incidências explícitas. O pareador reversor é independente e não altera o mapa ribbon de origem.

## Casos de referência

- **Disco de AH.7.367:** (phi) tem um ciclo de comprimento 2; interface de bordo com 2 vértices e 2 arestas.
- **Anel de AH.7.367:** (phi) tem dois ciclos de comprimento 1; duas interfaces circulares, cada uma com uma 0-célula e uma 1-célula.
- O pareamento reversor entre ciclos de igual comprimento é testado para todos os deslocamentos no caso de dois lados.

## Resultado matemático

**Demonstrado diretamente da definição de permutação:** os ciclos de (phi) particionam (D); cada ciclo finito não vazio define um complexo CW circular com o mesmo número de 0- e 1-células; a regra reversora é uma bijeção de arestas e identifica as extremidades de modo inverso.

**Verificado por testes:** extração no disco e no anel, cobertura disjunta dos darts, bijetividade dos pareamentos, rejeição de subdivisões incompatíveis, deslocamentos inválidos e entradas inconsistentes.

## Limite essencial

Este adaptador produz somente o **complexo CW unidimensional da fronteira**. Não constrói as 2-células internas da superfície ribbon, nem identifica automaticamente a cellulação completa exigida por AH.7.365/AH.7.366. A fronteira de uma superfície não determina, sozinha, como decompor seu interior em faces celulares. Portanto, não se afirma ainda um functor geral de patches ribbon para cellulações CW de superfície.

O próximo problema é enriquecer a representação com uma decomposição celular interna canônica — por exemplo, discos de vértice e retângulos de banda com subdivisões compatíveis — e provar que sua colagem reproduz a superfície ribbon original, não apenas sua fronteira.

## CI e homologação

A homologação depende da execução do workflow AH.7.371. O escopo de CI é a correção do adaptador combinatório de fronteira, não a reconstrução da superfície CW completa.

**Estado epistemológico:** interface de fronteira combinatória construída; reconstrução CW do interior permanece aberta.


## Homologação CI

- Execução inicial: [50048611121](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50048611121) — sucesso.
- Execução após o registro do diário: [50048649961](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50048649961) — sucesso.
- Verificador principal executado sem erro; suíte específica com 8 testes.
- Homologação limitada à extração e ao pareamento reversor do complexo CW de fronteira. A construção das 2-células internas permanece em aberto.

**Estado:** homologada computacionalmente para o escopo declarado.
