# Etapa 501 — lote piloto dos shards 2–5 — 15/12/2026

## Objetivo
Executar os quatro shards previstos no plano Stage500, usando o script congelado da branch `stage486-four-strand-depth-two-pilot`, sem alterar a branch experimental.

## Identidade pré-fixada
Os quatro shards têm oito raízes cada. Os hashes SHA-256 foram lidos do artefato oficial Stage500 (`borromean-stage500-capacity-plan`, artifact ID 16907886478) e congelados no validador:
- shard 2: `32a808b66da4ee1ebbb711f4192559e59991709c6d64d7d945eeb458cbf3ad5b`;
- shard 3: `84ba833c34d12f5d76ef3d51431f0341dd2130041b5fb9cfa66216534420fa43`;
- shard 4: `024fc66004e252000b9b165cebe61beec55083b469877d39e83259e2e7ef6116`;
- shard 5: `00d47da154bb187746bfd7c64a90509fd4582b0c7f57bf32e0c908ba37037975`.

## Execução
O workflow Stage501 executa os quatro jobs em paralelo (máximo 4), com timeout de 15 minutos por job. Cada job:
1. faz checkout da branch experimental congelada em diretório separado;
2. instala SymPy;
3. executa o script com quatro fios, partição 64, profundidade 2 e teto intermediário 8;
4. valida o hash e a cardinalidade contra os valores Stage500;
5. exige as verificações de ação fiel de Artin e preservação exata do colchete;
6. publica um artefato individual com retenção de 90 dias.

O validador reside na main. A branch experimental é apenas lida; nenhum commit é feito nela.

## Interpretação e critérios
Os certificados resultantes são resultados de reexecução do pipeline Stage486 para shards 2–5. Eles ampliam a cobertura computacional, mas não são uma auditoria independente no mesmo sentido metodológico das implementações independentes das Stages487/488. O lote só será considerado concluído depois de todos os quatro jobs passarem, seus artefatos serem recuperados e seus hashes/contagens serem reconciliados.

Não inferir zero melhoria antes de examinar os quatro certificados. Não generalizar para os 64 shards nem para equivalência irrestrita de palavras.

## Limites
Quatro fios; palavras brutas de comprimento até 4; 469 elementos distintos; BFS de profundidade 2; comprimento intermediário máximo 8. Não cobre conjugação geral, movimentos de Markov, nem otimalidade global. Nenhuma alegação de originalidade, prioridade ou novidade. Bibliografia preliminar. Estudo em andamento.

## Atualização parcial — shards 2 e 3 concluídos
Na execução 49597597344:
- job 152731712146 (shard 2): success; artefato 16909485512; SHA-256 do ZIP `820ed6a8ee5bc6c6a6300059c5aee69d4208d0429342b241aaaab083ec462c7f`.
- job 152731712327 (shard 3): success; artefato 16907584087; SHA-256 do ZIP `5be4961dcf920b67e4c2bfbd1bdd5fac37d0e270801ddf38f52118861f21e0b9`.
- Os hashes internos dos representantes canônicos conferem com o plano Stage500: shard 2 `32a808b66da4ee1ebbb711f4192559e59991709c6d64d7d945eeb458cbf3ad5b`; shard 3 `84ba833c34d12f5d76ef3d51431f0341dd2130041b5fb9cfa66216534420fa43`.
- Ambos os certificados registram zero raízes com melhoria estrita no objetivo, mas apenas no respectivo bairro BFS limitado de profundidade 2 e teto intermediário 8.
- Métricas observadas: shard 2 — 119.894 cortes cíclicos perfilados, 120.076 avaliações DP exatas; shard 3 — 125.234 cortes cíclicos, 125.418 avaliações DP exatas.
- Shards 4 e 5 permanecem em execução; a Etapa 501 continua aberta. Não extrapolar os dois resultados para os 64 shards.

## Auditoria posterior da execução 49597597344

Consulta direta aos jobs e artefatos da execução confirmou:
- shard 2: success; artefato 16909485512 presente;
- shard 3: success; artefato 16907584087 presente;
- shard 4: cancelled durante a etapa de cálculo; validação e upload não executados;
- shard 5: cancelled durante a etapa de cálculo; validação e upload não executados.

Os dois jobs cancelados não produziram certificados. A tentativa de reexecução individual foi recusada pela API porque a execução-pai foi reportada como ainda ativa. Portanto, não se deve descrever os shards 4 e 5 como concluídos nem como resultados negativos. O lote permanece incompleto: 2 de 4 shards homologados. Os dois certificados existentes não fecham a cobertura 2–5, muito menos 64/64.
