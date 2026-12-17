# Etapa 583-CZ.3-AH.7.358 — gênero induzido por emparelhamentos de fronteira

**Data:** 17/12/2026  
**Branch:** `main`.

## Pergunta
Dadas duas patches com ordens cíclicas fixas, todo emparelhamento bijetivo de seus darts de fronteira preserva planaridade?

## Modelo finito
Cada patch é um único vértice 4-valente com quatro darts livres em ordem cíclica. Os dois patches são disjuntos. Uma bijeção entre os quatro darts esquerdos e os quatro direitos cria quatro arestas. A rotação em cada vértice permanece fixa.

Para o mapa fechado, definimos α como a involução que emparelha darts de cada aresta, σ como a permutação das rotações e φ=σα. Os ciclos de φ são os ciclos de fronteira do espessamento ribbon. Com C componentes do grafo, o gênero orientável total é:
[
g=\frac{2C-(V-E+F_{\partial})}{2}.
]

## Resultado computacional exaustivo
As 4! = 24 bijeções foram enumeradas:
- gênero 0: 4 emparelhamentos;
- gênero 1: 20 emparelhamentos.

Nos casos planares, (V=2), (E=4), (C=1), (F_{\partial}=4), logo (V-E+F_{\partial}=2).
Nos casos de gênero 1, (V=2), (E=4), (C=1), (F_{\partial}=2), logo (V-E+F_{\partial}=0=2-2g).

Portanto, neste modelo específico, **não é verdade que todo emparelhamento de fronteira preserve planaridade**. A ordem cíclica relativa dos terminais importa.

## Limites e interpretação
É uma classificação exaustiva de 24 bijeções para duas patches 4-valentes com rotações fixadas. O cálculo demonstra a ocorrência de gêneros 0 e 1 neste modelo. Não estabelece ainda um critério universal necessário e suficiente para patches arbitrárias, nem traduz automaticamente o gênero positivo em um diagrama planar de nós: gênero é propriedade da superfície ribbon associada ao sistema de rotações.

## Arquivos
- `scripts/verify_stage583cz3ah7_358_boundary_pairing_genus.py`
- `scripts/tests/test_stage583cz3ah7_358_boundary_pairing_genus.py`
- `.github/workflows/verify-stage583cz3ah7-358.yml`

**Estado:** CI pendente.

## Auditoria da CI e correção dos fixtures
A primeira execução `50043614291` confirmou que o verificador principal executou, mas dois testes estavam com as etiquetas planar/gênero-1 trocadas: a bijeção identidade produz gênero 1 (χ=0), enquanto a bijeção que inverte a ordem cíclica do patch direito produz gênero 0 (χ=2). Os fixtures foram corrigidos no commit `ae9b5a3e6343f9ac5c7b782b99f84eb3fe4d082f`. A dependência pytest foi fixada em 9.2.0 no workflow (`d97004f80bd6fa324134cde9c3eb00edd2c8b6b2`). A execução disponível refere-se à versão anterior dos testes; **a versão corrigida ainda aguarda uma nova execução de CI**, portanto a etapa não está homologada.
