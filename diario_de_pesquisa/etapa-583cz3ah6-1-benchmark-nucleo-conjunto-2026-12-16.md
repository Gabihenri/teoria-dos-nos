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
## Resultado final — benchmark AH.6.1 aprovado

- CI concluído com sucesso: run `49786006281` — https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49786006281.
- Artefato ID `16993964471`; digest SHA-256 do ZIP `dbb86874141dd33880f4cdd458afe53333bc1de49f930bd38bbf0cf746777c09`.
- SHA-256 do JSON interno `5f75ab2e40c67f728400c2d2663e6ddb60d3f67ec4f55e7dbb6405a8c4d20876`.
- 10.000 joins reais processados pelo núcleo conjunto e reconciliados com as marginais AG; 64 joins pequenos confrontados célula a célula com enumeração direta 30×2.
- Tempo acumulado medido do núcleo conjunto + classificação nos 10.000 joins: 24 ms. O baseline integral levou 664.099 ms e atingiu 1.155.884 KiB de RSS.
- O baseline reproduziu 35.294 componentes, 188.735.227 caminhos, 41.436.748 pares de extremos, 747.421.394 junções candidatas, 629.743.355.272 decomposições e 157.435.838.818 ciclos C8.

**Decisão:** a projeção linear de cerca de 30 minutos para o núcleo conjunto em todos os joins é apenas estimativa de capacidade, não resultado. Ela é suficientemente favorável para autorizar a tentativa AH.6 global, sujeita a timeout e reconciliações estritas.
