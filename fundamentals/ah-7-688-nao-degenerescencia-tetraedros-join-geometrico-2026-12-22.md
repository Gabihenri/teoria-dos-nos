# AH.7.688 — não degenerescência exata dos tetraedros do join geométrico

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Dar o próximo passo após a compatibilidade de âncoras AH.687: verificar se cada tetraedro do join geométrico candidato tem volume orientado não nulo.

## Critério

Para cada aresta ([a,b]) do caminho e cada aresta ([c,d]) do ciclo triangular, o join produz o tetraedro ([a,b,c,d]). Calculamos exatamente
[
det(b-a,c-a,d-a).
]
O tetraedro é não degenerado se, e somente se, esse determinante é diferente de zero. A aritmética usa (mathbb{Q}), sem tolerâncias numéricas.

## Implementação

Criados:
- `scripts/verify_join_ball_tetrahedra.py`
- `scripts/tests/test_join_ball_tetrahedra.py`

Atualizado o workflow `.github/workflows/verify-oriented-tangle-transcription.yml` para executar os testes de AH.687 e AH.688 em push e pull request.

A auditoria verifica os 15 tetraedros do join fonte e os 15 do join alvo. Testes cobrem o caso não degenerado e uma configuração plana que deve ser rejeitada.

## Resultado e interpretação

O certificado positivo estabelece que todas as células tetraédricas listadas têm volume não nulo. Isso é uma condição necessária para uma triangulação geométrica tridimensional, mas não suficiente para provar que as células se intersectam apenas em faces comuns, que não há sobreposição, ou que a união é uma 3-bola embutida.

## Limite

A realização geométrica do join e a isotopia ambiente do patch R1 permanecem abertas. A AH.688 não deve ser interpretada como prova de R1 nem como homologação de G2.

## CI

CI **Verify oriented tangle transcription**, execução `51067113312`, job `157677943454`: `Ran 147 tests in 0.054s`, `OK`, conclusão `success`.
