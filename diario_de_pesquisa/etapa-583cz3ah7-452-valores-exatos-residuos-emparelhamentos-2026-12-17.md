# Etapa 583-CZ.3-AH.7.452 — igualdade dos multiconjuntos de valores residuais nos emparelhamentos

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Motivação

A AH.451 homologou a igualdade de quatro indicadores agregados em cada uma das 16 correspondências da bijeção AH.450. Esses indicadores não determinam, por si sós, os valores numéricos dos resíduos nem sua associação conjunta entre canais. A AH.452 testa uma propriedade estritamente mais forte.

## Pergunta

Para cada correspondência AH.450, os dois pares emparelhados possuem exatamente o mesmo multiconjunto de vetores inteiros
`(mst_cost_interaction, secondary_interaction)`, contando multiplicidades e ignorando apenas a ordem dos cenários?

## Método

- Reutilizar os registros exatos AH.429, sem recalcular nem modificar resíduos.
- Reunir, para cada par de arestas, os vetores conjuntos dos resíduos primário e secundário.
- Emparelhar os pares pela aresta companheira comum da bijeção AH.450.
- Comparar os multiconjuntos de vetores, preservando multiplicidades.
- Verificar as 16 correspondências e a exposição de cenários de cada lado.
- Testar a função de comparação com dados sintéticos, incluindo caso com marginais compatíveis mas distribuição conjunta diferente.

Arquivos:
- Verificador: `scripts/verify_stage583cz3ah7_452_exact_residual_value_pairing.py`
- Testes: `scripts/tests/test_stage583cz3ah7_452_exact_residual_value_pairing.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-452.yml`

## Limites

A igualdade de multiconjuntos, se confirmada, será válida apenas para os registros finitos AH.429 e as duas árvores primárias usadas na AH.450. Não será interpretada como causalidade, invariância topológica, equivalência de trajetórias ou propriedade universal. A comparação ignora a ordem interna dos cenários; não afirma uma correspondência cenário a cenário.

## Estado

Implementação publicada; aguardar cálculo integral e quatro testes antes de interpretar o resultado ou homologar.
