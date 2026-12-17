# Etapa 583-CZ.3-AH.7.406 — levantamento candidato das fatorações a movimentos de Nielsen

**Data:** 17/12/2026  
**Base:** AH.401, AH.402, AH.404 e AH.405

## Objetivo

Levantar as fatorações em operações elementares de matrizes para sequências explícitas de movimentos de Nielsen nas palavras dos cinco geradores sobreviventes.

## Método

Cada operação elementar sobre linhas é interpretada como operação sobre uma tupla ordenada de palavras de (F_5): permutar geradores, inverter um gerador ou substituir (w_i) por (w_iw_j^k). A sequência inversa das operações que reduzem a matriz relativa à identidade é aplicada à tupla de origem.

O verificador então calcula novamente a abelianização da tupla candidata e a compara com a matriz da tupla-alvo. Também compara, coordenada a coordenada, as palavras livres reduzidas da candidata com as palavras geométricas-alvo produzidas independentemente pela AH.401.

## Critério de interpretação

- Igualdade das matrizes: confirma somente a abelianização.
- Igualdade livre palavra a palavra: confirma que a sequência específica de movimentos de Nielsen transporta a tupla de origem à tupla-alvo.
- Se houver discrepância de palavras, ela não será descartada: indica que a fatoração matricial escolhida não é o levantamento correto, e exige outra sequência ou uma construção algébrica independente.

## Limite

Uma fatoração em GL(5,Z) não determina unicamente um levantamento a Aut(F5). O procedimento testa um levantamento determinístico, não afirma que todo levantamento possível foi explorado. Mesmo uma discrepância não prova inexistência de equivalência de Nielsen.

## Arquivos

- `scripts/verify_stage583cz3ah7_406_candidate_nielsen_lifts.py`
- `scripts/tests/test_stage583cz3ah7_406_candidate_nielsen_lifts.py`
- `.github/workflows/verify-stage583cz3ah7-406.yml`

CI aguardando execução; homologação depende do workflow.

## Resultado observado na CI

Workflow `50066148427`: **success**. O verificador executou as 18 transições e os quatro testes passaram.

- As 18 tuplas candidatas reproduzem exatamente as matrizes de abelianização das tuplas-alvo.
- Houve igualdade livre completa em **2 das 18 transições**.
- No total, **66 das 90 coordenadas** coincidiram palavra a palavra.
- Nas outras 16 transições, a sequência determinística levantada a partir da fatoração matricial não reproduziu integralmente a tupla geométrica-alvo.

Isto é um resultado informativo: a fatoração em matrizes não escolhe, por si só, o levantamento correto em (mathrm{Aut}(F_5)). As duas coincidências completas fornecem certificados explícitos para essas duas transições específicas; as demais permanecem sem certificado por este método. Não se conclui que sejam não equivalentes por Nielsen.

A AH.7.405 também possui execução CI concluída com sucesso (workflow `50065922728`).
