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

### Resultado preliminar do cálculo (ainda sem homologação)

A etapa de cálculo da execução `50097695692` terminou com sucesso e produziu alinhamento completo dos 578 cenários: 16 emparelhamentos, 57 igualdades e 5 divergências no total. Na aresta companheira excepcional `(1,3)`, os quatro cenários alinham-se assim: três coincidem e um diverge. A divergência única ocorre na chave assinada `(delta da aresta trocada = -1, delta da companheira = +1)`, com resíduos `(0,-6)` no lado `(0,1)` e `(0,2)` no lado `(2,3)`. Nos outros três cenários, os vetores são iguais.

A primeira execução falhou somente nos testes unitários: a função comparadora impunha globalmente 16 emparelhamentos, impedindo seu uso em uma fixture sintética de um emparelhamento. A validação de 16 emparelhamentos foi movida para `verify()`, onde pertence ao contrato dos dados completos; a função comparadora agora aceita subconjuntos para testes. Correção no commit `046198c76da121202d12391bc4815fb1a8e748c0`. A fixture foi também ajustada para testar uma igualdade e uma divergência.


## Homologação computacional — CI integral aprovada

A execução final [50098715466](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50098715466), no commit `046198c76da121202d12391bc4815fb1a8e748c0`, concluiu com `status=completed` e `conclusion=success`.

- O cálculo integral terminou com sucesso: 153 pares, 578 cenários, 16 emparelhamentos, 57 cenários coincidentes e 5 divergentes.
- Os três testes unitários passaram: invariância à ordem de armazenamento das arestas, rejeição de par de arestas incompatível e alinhamento sintético com uma igualdade e uma divergência.
- Na correspondência com aresta companheira `(1,3)), 3 dos 4 cenários coincidem. A única divergência ocorre na chave assinada `(-1,+1)): resíduo `(0,-6)` no lado da aresta `(0,1)` e `(0,2)` no lado da aresta `(2,3)`.

**Status: homologada computacionalmente.** A homologação atesta a execução do verificador e dos testes para os registros AH.429 e a bijeção AH.450; não demonstra invariância universal, causalidade ou uma propriedade topológica geral. A exceção observada permanece real no conjunto finito examinado.
