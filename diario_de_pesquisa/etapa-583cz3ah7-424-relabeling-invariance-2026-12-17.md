# Etapa 583-CZ.3-AH.7.424 — invariância por reindexação dos vértices

**Data:** 17/12/2026  
**Pré-requisitos:** AH.7.419–421 (MSTs, perfis cíclicos e seleção lexicográfica).

## Pergunta

Os resultados da hierarquia de otimização da AH.419–421 dependem dos rótulos numéricos atribuídos aos oito vértices, ou são preservados por qualquer isomorfismo obtido por permutação dos vértices?

## Método

- Recuperar as 18 arestas e seus pesos dos certificados Nielsen.
- Recuperar as duas MSTs primárias certificadas e seus perfis de ciclos.
- Aplicar exaustivamente as 8! = 40.320 permutações dos rótulos.
- Em cada permutação, transformar arestas, pesos e as duas árvores.
- Recalcular o custo primário e os escores dos ciclos fundamentais.
- Verificar que o minimizador secundário único é a imagem da árvore selecionada na AH.421.

## Critério de aprovação

Todas as 40.320 permutações devem preservar:
- custo mínimo primário 15;
- número de MSTs primárias igual a 2;
- escores secundários 124 e 132;
- mínimo secundário único 124;
- equivariância da árvore selecionada sob a permutação.

## Limites

O experimento trata da invariância combinatória sob reindexação/isomorfismo do grafo ponderado finito atual. Não demonstra invariância topológica de nós, nem propriedades universais de Aut(F5), nem minimalidade de palavras Nielsen fora do conjunto de arestas certificadas.

## Arquivos

- `scripts/verify_stage583cz3ah7_424_relabeling_invariance.py`
- `scripts/tests/test_stage583cz3ah7_424_relabeling_invariance.py`
- `.github/workflows/verify-stage583cz3ah7-424.yml`

Resultado aguardando CI.

## Resultado homologado

A CI **50073647645** concluiu com sucesso: **2 testes aprovados** (70,17 s).

- 8 vértices e 18 arestas.
- Todas as **40.320 permutações** dos rótulos foram examinadas.
- Custo primário da MST invariável: **15**.
- Número de MSTs primárias invariável: **2**.
- Escores secundários invariáveis: **124 e 132**.
- Mínimo secundário único invariável: **124**.
- Equivariância da árvore selecionada verificada em **40.320/40.320** casos.

### Interpretação

A hierarquia lexicográfica é invariante sob reindexação dos vértices neste grafo ponderado finito. A árvore selecionada acompanha a permutação dos rótulos, sem depender da numeração escolhida. Isso confirma invariância por isomorfismo/reindexação do objeto combinatório estudado; não transforma o escore em invariante topológico de nós nem autoriza generalização para outros sistemas Nielsen.

CI: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50073647645
