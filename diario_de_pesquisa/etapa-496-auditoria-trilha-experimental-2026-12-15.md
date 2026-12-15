# Etapa 496 — recuperação e auditoria da trilha experimental — 15/12/2026

## Objetivo

Recuperar o estado efetivo das etapas 487–495, verificar os limites de suas evidências e decidir o que pode ser levado à linha principal sem misturar resultados de apresentações distintas.

## Estado Git verificado

A branch `stage486-four-strand-depth-two-pilot` existe e seu HEAD observado é `5cca827a034c9411b5e95ae67c4787e4c66a79de`. Seu histórico contém commits das Etapas 487 a 495. A branch `main` permanece separada; esta etapa não faz merge da branch experimental.

## Auditorias independentes e cobertura

- Stage 487: auditoria independente do shard 0/64; CI run 49582020030 aprovada.
- Stage 488: auditoria independente do shard 1/64; CI run 49583713227 aprovada.
- A cobertura comprovada é de dois shards, não de 64. Não se extrapola a verificação independente para os shards não auditados.

## Resultados finitos recuperados

- Stage 489: vizinhança de profundidade 2, teto de comprimento 18, 454 palavras incluindo a base; pico de 14 estados em todos os cortes examinados.
- Stage 490: profundidade 4, teto 18, 16.827 palavras e 301.612 cortes cíclicos; todos os picos observados são 14.
- Esses resultados são finitos e centrados em uma palavra-base. Não demonstram mínimo global sobre todas as apresentações Markov-equivalentes.
- Stage 491: o espaço de pareamentos não cruzados para quatro fios tem Catalan C4=14 estados. A saturação da fronteira é uma propriedade do modelo/algoritmo de DP, não um invariante topológico.
- Stage 493: para cinco fios, C5=42; o autômato de subconjuntos atinge os 42 estados pela primeira vez na profundidade 10. A afirmação é sobre alcançabilidade de estados de conectividade, não sobre não anulação de todos os coeficientes Laurent.
- Stage 494: as estabilizações positiva e negativa reproduzem os fatores esperados do colchete para a palavra-base de quatro fios; a largura máxima sobre cortes cíclicos muda de 14 para 42. A palavra-base fecha em duas componentes, logo esses cálculos não são resultados sobre os anéis de Borromeu.

## Candidata de três fios

A Stage 495 experimental registra a palavra `(sigma_1 sigma_2^-1)^3`. O verificador Stage 496 recalcula:
- permutação de fios identidade;
- três ciclos, portanto três componentes no fecho;
- números de enlace par a par iguais a zero.

Essas condições são compatíveis com os anéis de Borromeu, mas não bastam isoladamente para identificar o tipo do enlace. A identificação deve ser fechada com diagrama/isotopia explícita ou com um cálculo independente do invariante de Milnor triplo μ123, cujo valor não nulo distingue a interação Borromeana do enlace trivial de três componentes.

## Decisão de homologação

A Stage 496 homologa a recuperação dos arquivos e a leitura conservadora dos resultados, mas não promove a pesquisa de largura da DP como resultado sobre Borromeu. A candidata de três fios fica como testemunha a identificar na próxima etapa. A trilha Stage 487–494 permanece experimental até que seus objetos e conclusões sejam incorporados seletivamente, com proveniência e escopo explícitos.

Nenhuma alegação de originalidade ou prioridade é feita. A bibliografia continua preliminar. O verificador e a comparação exata com o certificado versionado foram aprovados pela CI da branch `main` (run 49594386799). O estudo permanece em andamento.
