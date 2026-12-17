# Etapa 583-CZ.3-AH.7.452 — componentes fechadas na comparação de tangles orientados

**Data:** 17/12/2026  
**Frente:** reconstrução independente de G2, caso L=3  
**Branch:** `main`

## Motivação

A assinatura de conectividade orientada porto→porto não detecta componentes fechadas que não encontram a fronteira do disco. Portanto, dois tangles poderiam ter o mesmo pareamento dos portos e ainda diferir pela presença de círculos fechados no interior.

Essa diferença é topologicamente relevante: uma isotopia relativa à fronteira preserva o número de componentes fechadas. O verificador precisava registrar essa condição necessária adicional.

## Implementação

Foi adicionada `closed_component_count(tangle)` em `scripts/verify_oriented_tangle_transcription.py`.

O algoritmo:
- percorre cada arco orientado ainda não visitado;
- atravessa cada crossing pela continuação no semiarco oposto da mesma strand;
- separa percursos que terminam em portos daqueles que retornam a um arco já visitado;
- conta os ciclos fechados que não encontram a fronteira.

A função é chamada por `relative_boundary_errors`. Uma diferença na quantidade de componentes fechadas agora gera o erro `closed component count differs`.

## Teste discriminante

Foi construído um tangle sintético de referência e outro com a mesma parte relativa à fronteira, acrescido de duas componentes fechadas formadas por crossings.

O teste confirma simultaneamente:
1. ambos os tangles passam em `validate_tangle`;
2. a assinatura porto→porto é idêntica;
3. o primeiro possui zero componentes fechadas e o segundo possui duas;
4. a comparação relativa à fronteira rejeita o par.

## CI

Workflow `Verify oriented tangle transcription`: **50169062339**, conclusão **success**.  
Job: `154711906650`.  
Resultado do log: **16 testes executados, 16 aprovados**.

A execução anterior no commit `1c94028a` também passou, mas a homologação desta etapa corresponde à execução sobre o commit que inclui o novo teste e a implementação final.

## Limites

- A contagem cobre componentes fechadas que contenham pelo menos um crossing.
- O modelo de dados atual não representa explicitamente um círculo fechado sem crossings; essa extensão exigirá um registro de componentes/arcos sem vértices.
- A contagem de componentes não classifica nós ou enlaces fechados: dois componentes fechados podem ter tipos de nó distintos e a mesma contagem.
- Igualdade da conectividade de fronteira e da contagem de componentes continua sendo apenas condição necessária, não prova de isotopia relativa à fronteira.
- Nada nesta etapa transcreve os crossings da figura G2 nem valida os movimentos R3, R1 e R2 da fonte primária.

## Consequência para G2

A auditoria de G2 deve manter três camadas distintas:
1. orientação dos portos;
2. pareamento orientado dos portos e contagem das componentes fechadas;
3. equivalência planar relativa à fronteira, com embedding, over/under e movimentos locais certificados.

A etapa atual reforça a segunda camada, sem promover o estado de G2 para validado ou refutado.

## Próximo passo

Ampliar o esquema de dados para representar componentes fechadas sem crossings e, em paralelo, confrontar a transcrição externa de portos com a figura primária, sem importá-la como se fosse reconstrução independente.
