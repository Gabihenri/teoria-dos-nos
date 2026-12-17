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

## Resultados computacionais

A execução integral da CI `50094116584` (commit `9382d92e1126e432125acfbf28361914f2e05c46`) concluiu o cálculo comparativo e os quatro testes unitários com sucesso. Job `154447928392`; etapa de cálculo concluída e etapa de testes concluída. Os testes levaram 162,717 s e terminaram com `OK`.

Conservação global:
- 153 pares distintos;
- 578 cenários válidos;
- 16 correspondências pela aresta companheira comum;
- cada correspondência conserva o mesmo número de cenários nos dois pares: 15 correspondências com 4 cenários por par e uma com 2 cenários por par.

**Resultado central:** as quatro métricas comparadas coincidem em todas as 16 correspondências:
- vetor `state_counts`: 16/16;
- cenários com interação primária não nula: 16/16;
- cenários com interação secundária não nula: 16/16;
- cenários com união residual não nula: 16/16.

A inspeção dos perfis individuais mostra dois padrões:
- Nas correspondências com arestas companheiras `(0,2)` e `(1,3)`, ambos os pares têm `none=2`, `secondary_only=2`, sem estados primários ou simultâneos; há 2 cenários secundários e 2 cenários na união.
- Nas outras 14 correspondências, ambos os pares têm todos os cenários no estado `none`; as três contagens de incidência não nula são zero.

Portanto, dentro do censo fixo AH.429 e da bijeção AH.450, a correspondência preserva integralmente os quatro perfis residuais examinados. Isso é uma igualdade observada e verificada neste conjunto finito, não uma lei universal nem uma consequência geral de qualquer troca de árvore.

## Homologação computacional

- CI: [50094116584](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50094116584) — cálculo concluído e 4/4 testes aprovados.
- A homologação cobre a comparação dos registros e as invariantes de conservação explicitadas; não demonstra causalidade, invariância topológica ou universalidade.
