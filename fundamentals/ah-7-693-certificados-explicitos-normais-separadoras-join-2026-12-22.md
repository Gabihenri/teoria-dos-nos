# AH.7.693 — certificados explícitos de normais separadoras dos complexos join

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Aplicar a viabilidade linear exata da AH.692 aos pares de tetraedros que compartilham uma aresta ou vértice e registrar as normais racionais encontradas, em vez de guardar somente um booleano.

## Reconstrução da solução

A eliminação de Fourier–Motzkin foi estendida com retro-substituição racional. Durante cada eliminação são guardadas as desigualdades positivas e negativas; depois de resolver as variáveis restantes, escolhemos um valor racional entre os limites inferior e superior. A solução reconstruída é uma tripla racional.

## Certificado

Para cada par resolvido, o certificado registra os dois tetraedros, os vértices comuns e uma normal (n\in\mathbb Q^3). A normal é verificável diretamente: é ortogonal à aresta comum, quando aplicável, e os vértices restantes dos dois tetraedros têm produtos escalares estritamente de sinais opostos relativamente ao vértice-base.

## Implementação

- `scripts/audit_join_tetrahedron_lower_dimensional_pairs.py`: `_fm_solution` e `FeatureSeparationCertificate`.
- `scripts/audit_join_ball_feature_certificates.py`: coleta certificados para os joins fonte e alvo.
- `scripts/tests/test_join_tetrahedron_lower_dimensional_pairs.py`: verifica a solução racional e a normal.
- `scripts/tests/test_join_ball_feature_certificates.py`: verifica coleta dos certificados fonte/alvo.
- Workflow de CI atualizado.

## Limite

Esta etapa produz certificados explícitos para pares com aresta ou vértice comum que admitem o separador. Não resolve pares disjuntos sem eixo SAT, não certifica todos os 105 pares de cada complexo e não prova que a união seja uma 3-bola embutida. O estado da isotopia ambiente R1 e de G2 não muda.

## CI

CI **Verify oriented tangle transcription**, execução `51069699548`, job `157686852491`: `Ran 159 tests in 0.199s`, `OK`, conclusão `success`. A primeira execução dos novos testes identificou que variáveis livres podiam ser omitidas na retro-substituição; corrigimos a reconstrução para preservar coordenadas não restringidas e a execução seguinte passou.