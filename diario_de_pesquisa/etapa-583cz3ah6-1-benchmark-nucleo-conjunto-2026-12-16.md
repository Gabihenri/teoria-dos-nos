# Etapa 583-CZ.3-AH.6.1 — benchmark ampliado do núcleo conjunto

**Data:** 16/12/2026  
**Estado:** workflow em execução; benchmark ainda não homologado.

## Motivação

AH.5 homologou a integração em 1.000 joins reais e comparou 64 joins pequenos com oráculo direto 30×2. Isso não mede o custo de aplicar o núcleo conjunto em todos os 747.421.394 joins candidatos. Antes do censo global AH.6, esta etapa mede o tempo acumulado do núcleo em 10.000 joins reais, sem alterar o baseline AG.

## Procedimento

- Reutiliza a mesma entrada CC arquivada, proveniência pré-soma e equações esparsas verificadas por SHA-256.
- Reexecuta o censo AG integral para preservar os controles globais já homologados.
- Executa `packed_pair_state_census_sorted` e `classify` nos primeiros 10.000 joins reais.
- Reconcilia as marginais palavra D8 e holonomia em cada join.
- Compara até 64 joins pequenos, quando elegíveis, com oráculo direto independente em todas as 60 células.
- Mede separadamente o tempo acumulado do núcleo AH.4 + classificação nos 10.000 joins; o tempo total e o pico RSS também são registrados.

## Arquivos

- `scripts/borromean_stage583cz3ah6_1_joint_kernel_benchmark.cpp`
- `.github/workflows/verify-stage583cz3ah6-1.yml`
- Execução: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49785991213
- Commits do código/workflow: `9e8d43a833ff161a73547edd55d608bf1eb3910d`, `d9458bddfd3806aad338cffe60a5ab5d8771197e`, correção do workflow `4c6b051479cb4753e186e5d7b34cfcc9bee76a88`, correção do identificador JSON `ef5791418c48606a8e7ac21146eca76e38bb3829`.

## Critério de decisão

Não extrapolar para o censo integral antes de inspecionar o tempo medido, a memória e a taxa de joins processados. A projeção linear será apenas estimativa operacional; deverá incluir margem para a distribuição não uniforme dos tamanhos de fatia. Se o custo for inviável, estudar uma estratégia de agregação/batching por assinaturas de estado antes de lançar AH.6.

## Limite científico

O alvo é a distribuição conjunta na matriz rotulada fornecida. As palavras L/R dependem da apresentação e rotulação da matriz; não são declaradas invariantes topológicas do enlace de Borromeu.