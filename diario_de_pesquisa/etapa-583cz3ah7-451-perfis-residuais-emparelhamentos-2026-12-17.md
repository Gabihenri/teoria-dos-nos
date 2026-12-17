# Etapa 583-CZ.3-AH.7.451 — perfis residuais nos emparelhamentos por aresta companheira

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

A bijeção individual certificada na AH.450, que emparelha pares por uma aresta companheira comum e reverte suas classes geométricas, também preserva os perfis de resíduos dos pares?

## Método

Para cada uma das 16 correspondências AH.450, recuperar os registros de par da AH.446 e comparar quatro métricas:
1. vetor de estados `none/primary_only/secondary_only/both`;
2. número de cenários com interação primária não nula;
3. número de cenários com interação secundária não nula;
4. número de cenários com união residual não nula.

A etapa contabiliza quantas das 16 correspondências preservam cada métrica e mantém os perfis individuais para auditoria. Não pressupõe que os perfis sejam iguais.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_451_companion_residual_profiles.py`
- Testes: `scripts/tests/test_stage583cz3ah7_451_companion_residual_profiles.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-451.yml`

## Limites

A comparação reutiliza os registros fixos AH.429 e o emparelhamento AH.450; não recalcula resíduos nem altera classificações. Eventuais igualdades são descritivas, não evidência de causalidade, invariância topológica ou universalidade. A análise permanece condicionada às duas árvores primárias examinadas.

## Estado

Implementação publicada; CI pendente. Os resultados comparativos só serão interpretados após o cálculo e os testes.
