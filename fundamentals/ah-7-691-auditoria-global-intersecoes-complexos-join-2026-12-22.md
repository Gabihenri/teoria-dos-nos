# AH.7.691 — auditoria global das interseções dos complexos join

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Integrar a não degenerescência AH.688, os testes de pares com face compartilhada AH.689 e os critérios conservadores de pares com aresta, vértice ou nenhum vértice comum AH.690.

## Procedimento

Para cada um dos joins fonte e alvo:
1. construir os 15 tetraedros ( [p_i,p_{i+1},c_j,c_{j+1}] );
2. verificar determinantes de volume não nulos;
3. classificar todos os (inom{15}{2}=105) pares;
4. certificar pares que compartilham face por lados opostos;
5. certificar pares que compartilham aresta ou vértice por plano estritamente separador;
6. certificar pares sem vértices comuns por SAT;
7. manter todo par não certificado como inconclusivo.

## Implementação

Criados:
- `scripts/audit_join_ball_global_intersections.py`
- `scripts/tests/test_join_ball_global_intersections.py`

Atualizado o workflow de CI para incluir a auditoria global e seus testes.

O relatório separa os totais de pares fonte e alvo, os certificados por dimensão e os casos inconclusivos. O resultado positivo exige não degenerescência de todas as células e zero pares inconclusivos nos dois complexos.

## Resultado interpretativo

A auditoria foi integrada sem promover casos inconclusivos a certificados. Para a fixture atual, os testes exigem explicitamente que existam pares ainda não resolvidos. Assim, o verificador confirma que a análise global cobre 105 pares em cada complexo, mas não declara que a realização geométrica proposta seja um embedding.

## Limites

Os planos separadores para arestas e vértices são critérios suficientes, não necessários. O SAT estrito para pares disjuntos também pode deixar configurações tangentes ou casos degenerados inconclusivos. A etapa não constrói nova geometria nem prova que a união é uma 3-bola embutida. A isotopia ambiente R1 permanece aberta; G2 não é homologada.

## CI

CI **Verify oriented tangle transcription**, execução `51068662544`, job `157683266414`: `Ran 155 tests in 0.408s`, `OK`, conclusão `success`. A primeira integração revelou um erro de identificação de coordenadas no ramo de face compartilhada; corrigimos os dois acessos e repetimos a CI com sucesso.
