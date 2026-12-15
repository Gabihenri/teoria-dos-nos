# Etapa 495 — correção da identificação do enlace — 15/12/2026

## Pergunta

Os experimentos de palavras de trança das Etapas 470 e 494 podem ser descritos como experimentos sobre os anéis de Borromeu?

## Auditoria da Etapa 470

A leitura direta de `scripts/borromean_stage470_adversarial_laurent_search.py` mostra que a etapa:
- gera palavras pseudoaleatórias em grupos de tranças de 2, 3 e 4 fios;
- aplica mutações de uma letra e aceita melhorias segundo uma pontuação de suporte Laurent, tamanho de coeficientes e estados vivos da DP;
- confere igualdade algébrica do colchete por duas implementações.

O protocolo não impõe que o fecho tenha três componentes, não verifica os números de enlace par a par, não calcula invariantes de Milnor e não compara o tipo do enlace com o enlace de Borromeu. Logo, a Etapa 470 é um teste genérico de estresse algorítmico para palavras de trança. O prefixo `borromean_` nos nomes dos arquivos é apenas um identificador histórico do projeto e não certifica o tipo topológico dos fechos.

A conclusão é deliberadamente precisa: a Etapa 470 não construiu nem certificou os anéis de Borromeu. Esta auditoria não afirma que nenhum fecho individual gerado poderia coincidir por acaso com esse enlace; tal afirmação exigiria identificar cada palavra testemunha e verificar seu tipo.

## Auditoria do artefato experimental da Etapa 494

O commit experimental `cd373424dd70f6d58026837fd05ba30a05458d75` foi recuperado diretamente e seu script/certificado foram lidos. A palavra-base de 16 cruzamentos em quatro fios tem permutação de fios com dois ciclos. Portanto, seu fecho tem exatamente duas componentes e não pode ser o enlace de Borromeu, que tem três componentes.

A verificação da Etapa 494 sobre o colchete e as estabilizações de Markov permanece uma afirmação algébrica sobre essa palavra-base e suas estabilizações. Ela não identifica a palavra-base como Borromeu.

## Resultado e limites

1. Corrige-se a classificação: as Etapas 470 e 494, tal como implementadas, não são experimentos identificados sobre os anéis de Borromeu.
2. A Etapa 470 permanece útil como teste computacional genérico de crescimento Laurent e da DP.
3. A Etapa 494 registra corretamente a dependência da largura da DP em relação à apresentação neste exemplo: 14 estados de pico na palavra-base e 42 após estabilização, com igualdade exata do fator de Markov no colchete.
4. A largura da DP não é invariante topológico; os resultados não provam um mínimo global entre apresentações Markov-equivalentes.
5. Nenhum resultado de originalidade ou prioridade é reivindicado. A bibliografia permanece preliminar e o estudo continua em andamento.

## Verificador

`scripts/borromean_stage495_link_identification_audit.py`

O verificador audita estaticamente o escopo da Etapa 470 e calcula o número de componentes do fecho da palavra-base da Etapa 494 pela decomposição em ciclos da permutação de fios.

**Status:** verificador e comparação do certificado aprovados na CI da branch `main` (run 49593730196).
