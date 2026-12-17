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

Implementação e testes sintéticos publicados. A primeira fixture de alinhamento tinha expectativa incorreta: as duas chaves assinadas do exemplo produzem duas divergências, não uma coincidência e uma divergência. A expectativa foi corrigida no commit `f2e124e89da36e381d754e8273a49b4f4e14679d`.

A execução inicial `50097695692` permaneceu sem atualização de estado após o início do cálculo. Uma nova execução foi disparada pelo commit de correção: [50098167912](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50098167912), ainda em andamento na etapa de cálculo quando esta nota foi atualizada.

**Status: pendente de CI.** Nenhuma conclusão sobre quais cenários explicam a exceção foi registrada. Não inferir alinhamento cenário a cenário a partir dos multiconjuntos da AH.452.

## Limites

Mesmo que a execução confirme coincidências ou diferenças específicas, o resultado será descritivo e restrito aos 578 cenários válidos, aos registros AH.429 e às 16 correspondências AH.450. Não demonstra invariância universal, causalidade ou propriedade topológica.
