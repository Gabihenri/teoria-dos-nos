# Etapa 583-CZ.3-AH.7.356 — mapas planares desconexos e ciclos de fronteira

**Data:** 17/12/2026  
**Branch:** `main`.

## Motivação
AH.7.348 validava mapas conexos com característica de Euler 2. AH.7.353 tratou dois fixtures desconexos e usou uma relação de ciclos de fronteira. Esta etapa extrai essa distinção para um validador geral de mapas combinatórios possivelmente desconexos.

## Estrutura
- α: involução que emparelha darts de cada aresta;
- σ: permutação de rotação cíclica nos vértices;
- τ: passagem pelos fios (pares opostos nos cruzamentos);
- φ = σα: permutação cujos ciclos são ciclos de fronteira do espessamento em faixa.

O grafo de projeção é decomposto em C componentes. O código verifica:
[
V-E+F_{\partial}=2C,
]
onde (F_{\partial}) conta ciclos de fronteira do espessamento em faixa.

## Cuidado topológico
Para C>1, (F_{\partial}) não deve ser confundido com o número de regiões complementares do grafo na esfera. A relação acima é a contagem de ciclos de fronteira do espessamento em faixa de um grafo planar, equivalente à soma das características de Euler dos componentes espessados. O número de regiões complementares da união planar desconexa segue outra contagem.

## Experimento
Revalidação de dois fixtures de AH.7.353:
- duas circunferências de projeção disjuntas: V=2, E=2, C=2, F_boundary=4;
- projeção conectada com dois cruzamentos: V=2, E=4, C=1, F_boundary=4.

Ambos têm dois componentes de fio. O validador confirma a relação (V-E+F_{\partial}=2C).

## Limites
O módulo valida mapas fornecidos e calcula ciclos de fronteira e fios. Não executa cirurgia de mapa, não cola rotações ao longo de uma fronteira comum e não reconhece movimentos de Reidemeister gerais.

## Arquivos
- `scripts/verify_stage583cz3ah7_356_disconnected_plane_map.py`
- `scripts/tests/test_stage583cz3ah7_356_disconnected_plane_map.py`
- `.github/workflows/verify-stage583cz3ah7-356.yml`

**Estado:** CI pendente.
