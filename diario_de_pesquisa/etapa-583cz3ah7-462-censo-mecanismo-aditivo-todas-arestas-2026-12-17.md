# Etapa 583-CZ.3-AH.7.462 — censo do mecanismo aditivo em todas as arestas

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

O mecanismo demonstrado para as quatro arestas da classe excepcional é exclusivo delas ou aparece em outras arestas do grafo ponderado auxiliar?

## Critério de classificação

Uma aresta é classificada como plenamente aditiva no domínio discreto admissível se, para cada incremento testado:
1. a família completa de árvores geradoras primariamente mínimas permanece inalterada;
2. a aresta perturbada permanece ausente de todas essas árvores;
3. o coeficiente de sensibilidade do escore secundário é 1 em cada árvore primariamente mínima;
4. todos os escores secundários sofrem exatamente o deslocamento uniforme `delta`.

O verificador também calcula casos parciais, em que as condições valem apenas para parte dos incrementos. Cada escore calculado pela identidade de sensibilidade é conferido por recomputação direta independente do funcional.

## Implementação

- Verificador: `scripts/verify_stage583cz3ah7_462_all_edge_additive_mechanism.py`
- Testes: `scripts/tests/test_stage583cz3ah7_462_all_edge_additive_mechanism.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-462.yml`

O domínio usa `delta ∈ {-3,-2,-1,+1,+2,+3}`, excluindo somente perturbações que tornem o peso não positivo. A enumeração é exata sobre as árvores geradoras do grafo finito.

## Resultado do censo exato

**Homologada** na CI `50106025993` (cálculo integral, artefato JSON e testes unitários aprovados).

Das 18 arestas:
- **4 plenamente aditivas** em todo o domínio admissível: `(1,5), (1,6), (4,6), (5,6)`;
- **6 parcialmente aditivas**:
  - `(0,4)): incrementos (+1,+2,+3);
  - `(0,6),(3,5),(3,7),(4,7),(5,7)): incrementos (-1,+1,+2,+3);
- **8 sem incremento aditivo completo** no domínio: `(0,1),(0,2),(1,3),(2,3),(2,4),(2,7),(4,5),(6,7)`.

A verificação independente por recomputação direta do funcional secundário coincidiu com a identidade de sensibilidade em todos os cenários calculados.

**Conclusão delimitada:** neste grafo e no domínio discreto testado, as quatro arestas da classe numérica excepcional são exatamente as quatro que satisfazem integralmente o critério aditivo. A classificação não afirma que sejam as únicas em outros domínios ou grafos.

## Relação com resultados anteriores

A AH.460 homologada certificou o mecanismo nas quatro arestas `(1,5), (1,6), (4,6), (5,6)`. A AH.462 verifica se há outras arestas com o mesmo comportamento, sem assumir a resposta.

## Limites

A classificação vale somente para esta instância e para o domínio discreto especificado. Não demonstra robustez contínua, equivalência de nós/enlaces ou um invariante topológico.

## Homologação

**Homologada** na CI `50106025993`.
