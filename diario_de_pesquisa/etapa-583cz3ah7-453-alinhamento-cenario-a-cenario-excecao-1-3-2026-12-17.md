# Etapa 583-CZ.3-AH.7.453 — alinhamento cenário a cenário da exceção (1,3)

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Motivação

A AH.452 encontrou igualdade dos multiconjuntos conjuntos de resíduos em 15 das 16 correspondências da AH.450. A única exceção corresponde à aresta companheira (1,3). Como a AH.452 ignora a ordem dos cenários, não determina em qual configuração assinada surge a divergência.

## Pergunta

Ao alinhar cada par de registros pelas perturbações assinadas da aresta trocada e da aresta companheira, em quais cenários os vetores `(mst_cost_interaction, secondary_interaction)` coincidem ou divergem?

## Método implementado

- Reutilizar exclusivamente os registros AH.429 e a bijeção AH.450.
- Para o lado esquerdo, identificar a aresta trocada (0,1); para o lado direito, (2,3).
- Construir a chave de cenário `(delta da aresta trocada, delta da aresta companheira)`.
- Alinhar registros pelas chaves assinadas, sem depender da ordem das arestas nos registros.
- Comparar os vetores inteiros residuais cenário a cenário para todas as 16 correspondências.
- Validar cardinalidade, ausência de arestas duplicadas, correspondência dos pares e alinhamento completo.

Arquivos:
- Verificador: `scripts/verify_stage583cz3ah7_453_exception_scenario_alignment.py`
- Testes: `scripts/tests/test_stage583cz3ah7_453_exception_scenario_alignment.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-453.yml`

## Estado computacional

Implementação e testes sintéticos publicados. A fixture sintética foi refinada em duas passagens: primeiro, foi identificada uma expectativa inconsistente; em seguida, optou-se por corrigir os dados sintéticos para preservar o objetivo do teste — um cenário coincidente e um divergente. O estado final da fixture e suas expectativas está no commit `8f5a27e90420c5ab9d33906c9d6fdabc265ce974`.

A execução `50097695692` concluiu o cálculo com sucesso e avançou para os testes unitários; a execução `50098167912` ainda estava na etapa de cálculo na última consulta. A nova alteração da fixture disparou uma terceira execução, a ser identificada e acompanhada.

**Status: pendente de CI.** Nenhuma conclusão sobre quais cenários explicam a exceção foi registrada. Não inferir alinhamento cenário a cenário a partir dos multiconjuntos da AH.452.

## Limites

Mesmo que a execução confirme coincidências ou diferenças específicas, o resultado será descritivo e restrito aos 578 cenários válidos, aos registros AH.429 e às 16 correspondências AH.450. Não demonstra invariância universal, causalidade ou propriedade topológica.
