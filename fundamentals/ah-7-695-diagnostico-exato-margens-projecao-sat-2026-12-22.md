# AH.7.695 — diagnóstico exato das margens de projeção SAT

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Investigar pares de tetraedros disjuntos no sentido combinatório que permanecem inconclusivos no inventário AH.694. A ausência de um eixo SAT com separação estrita não deve ser confundida com prova de sobreposição indevida.

## Diagnóstico

Para cada eixo candidato do SAT — normais às faces dos dois tetraedros e produtos vetoriais entre direções de arestas — calculamos exatamente as projeções dos dois tetraedros.

Definimos a margem orientada simétrica

\[
g(n)=\max\{\min(B_n)-\max(A_n),\;\min(A_n)-\max(B_n)\}.
\]

- Se (g(n)>0), há separação estrita nesse eixo.
- Se (g(n)=0), os intervalos de projeção se tocam nesse eixo.
- Se (g(n)<0), os intervalos se sobrepõem nesse eixo.

Se algum eixo tem margem positiva, o par é certificado disjunto. Se nenhum tem margem positiva, o relatório conta e registra os eixos com margem zero e negativa. Como os eixos SAT usados são os eixos completos para poliedros convexos, a ausência de separação estrita indica que o SAT não certifica disjunção; não se declara automaticamente se a interseção é apenas tangencial ou tem interior comum.

## Implementação

Atualizado `scripts/audit_join_ball_pair_inventory.py` para incluir diagnóstico de margens exatas em pares disjuntos inconclusivos. Atualizado `scripts/tests/test_join_ball_pair_inventory.py` com teste que exige os diagnósticos de eixos de margem zero e de projeções sobrepostas.

## Limite

Este diagnóstico classifica o comportamento dos intervalos projetados, mas não calcula a dimensão nem a estrutura da interseção geométrica. Os pares inconclusivos continuam sem certificado de disjunção. A etapa não prova que os complexos sejam embeddings PL nem demonstra isotopia ambiente R1.

## CI

CI **Verify oriented tangle transcription**, execução `51070447183`, job `157689377416`: `Ran 163 tests in 0.554s`, `OK`, conclusão `success`.