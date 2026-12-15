# Etapa 480 — vizinhança de reescritas locais de tranças — 15/12/2026

## Pergunta

A ausência de melhorias por grafias alternativas na bola de comprimento quatro (Etapa 479) persiste quando ampliamos a busca por reescritas locais equivalentes aplicadas uma vez às representantes shortlex?

## Método

Para cada representante shortlex de cada elemento distinto da bola de palavras de Artin de comprimento até quatro, gerar:
1. comutações distantes adjacentes, com sinais arbitrários;
2. relações de Yang–Baxter positivas e suas inversas negativas;
3. inserção de um par adjacente inverso em qualquer posição.

Cada candidata é mantida apenas se sua ação de Artin em (F_n) coincide exatamente com a da palavra original. Para cada conjugador alternativo, formar (x\beta x^{-1}), verificar a igualdade exata do colchete do fecho e avaliar todos os cortes cíclicos com a mesma função objetivo das etapas anteriores.

## Critério de sucesso

A CI deve contabilizar as reescritas e cortes, verificar a igualdade de elemento pela ação fiel de Artin, confirmar a preservação exata do colchete e comparar o melhor perfil de cada elemento com sua representante shortlex.

## Limitações

A vizinhança contém apenas uma aplicação de cada família local especificada. Não é o fecho transitivo das relações, não enumera todas as palavras equivalentes, não resolve conjugação e não inclui movimentos de Markov. Ausência de melhoria nesta vizinhança não prova otimalidade global.


## Auditoria computacional e execução por largura

A otimização do cache cíclico foi testada antes da busca. Os quatro testes unitários passaram em CI: palavras periódicas são avaliadas apenas nas rotações distintas; palavras aperiódicas mantêm todas as rotações distintas; os perfis armazenados coincidem com avaliações independentes do DP; e uma segunda consulta à mesma classe cíclica não executa DP adicional.

A execução monolítica inicial não produziu certificado observável e foi substituída por três trabalhos independentes (2, 3 e 4 fios), com progresso nos logs e um artefato por largura. Essa separação preserva a mesma vizinhança matemática e permite isolar o custo de cada caso.

### Resultado parcial — 2 fios

A CI do caso de 2 fios concluiu com sucesso. Certificado: `borromean_stage480_one_step_braid_rewrites_n2.json`.

| Medida | Valor |
|---|---:|
| Palavras brutas na bola de comprimento 4 | 31 |
| Elementos distintos | 9 |
| Reescritas equivalentes verificadas | 38 |
| Cortes de reescritas avaliados | 1.568 |
| Avaliações do perfil DP, incluindo a base compartilhada | 1.897 |
| Entradas do cache cíclico | 47 |
| Elementos com melhoria | 0 |

As verificações do certificado registram igualdade exata pela ação de Artin, preservação exata do colchete do fecho e contabilização das palavras. O melhor perfil permaneceu `(11, 10, 1, 2)`, tanto antes quanto depois das reescritas locais.

### Execução pendente

Os trabalhos de 3 e 4 fios continuam sem conclusão observável no momento deste registro. Os logs desses trabalhos ainda não estão acessíveis pelo endpoint de logs consultado; não inferir progresso interno nem resultado a partir disso. A etapa permanece **parcial e não homologada** até os dois certificados restantes serem produzidos e auditados.

A branch experimental contém a instrumentação, o workflow em matriz e este registro parcial. A `main` não foi alterada. Nenhuma conclusão de otimalidade global é autorizada por este experimento finito.

**Status:** parcial — caso de 2 fios aprovado; casos de 3 e 4 fios aguardando CI; não homologada.


## Atualização de acompanhamento — CI corrigida

A revisão do agregador identificou que a condição anterior `raw_words >= distinct_elements` não validava a cobertura da partição. O código foi fortalecido para reenumerar independentemente `words_through_length(4, 4)`, recalcular as classes pela ação de Artin e exigir os valores exatos (1.555 palavras brutas, 469 representantes) e as cardinalidades esperadas dos dez lotes: `[47,47,47,47,47,47,47,47,47,46]`.

A nova execução correspondente é a run **49558734999**, no commit `c0b9e948ad7b1f8575a2e7e6920c45bbf1eb5a8e`. Na última consulta, seu estado remoto permaneceu `in_progress`, com 1 de 12 trabalhos concluído e 11 trabalhos ainda na etapa principal de comparação. Apenas o artefato de 2 fios estava publicado. O campo `updated_at` da execução não avançou desde 14:06:43 UTC; a consulta de logs por trabalho retornou 404/BlobNotFound. Isso caracteriza uma execução sem progresso observável pela API consultada, mas não prova por si só que os processos computacionais estejam mortos.

### Limite da auditoria de partição

O agregador agora verifica a cardinalidade independente de cada bucket, mas os certificados individuais atuais armazenam contagens e não as identidades dos representantes. Assim, a validação garante que as quantidades dos dez lotes correspondem à partição determinística esperada, porém não compara um digest de cada lista efetivamente processada com um digest independente. A próxima revisão do protocolo de certificados deve acrescentar uma serialização canônica e hash SHA-256 da lista de representantes por shard, com recomputação independente no agregador.

Não se iniciou nova execução nem se fez push durante a execução pendente, para evitar o cancelamento automático configurado em `concurrency.cancel-in-progress`. A branch principal permaneceu em `e2aa89dafa53bcb55e5d94ffefb1287ce5b5b1ea`; a branch experimental permaneceu em `c0b9e948ad7b1f8575a2e7e6920c45bbf1eb5a8e` neste acompanhamento.

**Decisão:** Etapa 480 continua parcial e não homologada. Não iniciar a Etapa 481 até resolver a execução pendente, validar os certificados 3/4 fios e fechar a auditoria de identidade dos shards.


## Resultado consolidado da execução corrigida — 15/12/2026

A execução GitHub Actions **49558734999** concluiu com sucesso: **13/13 jobs**, incluindo o agregador. O certificado agregado de quatro fios foi produzido e auditado. Os certificados de 2, 3 e 4 fios registram igualdade exata das ações de Artin nas reescritas retidas e preservação exata dos polinômios de fecho.

| Fios | Palavras brutas | Elementos distintos | Reescritas equivalentes | Cortes de reescritas | Elementos melhorados | Melhor perfil antes/depois |
|---:|---:|---:|---:|---:|---:|---|
| 2 | 31 | 9 | 38 | 1.568 | 0 | `[11,10,1,2]` |
| 3 | 341 | 115 | 1.636 | 57.408 | 0 | `[59,17,9,5]` |
| 4 | 1.555 | 469 | 11.502 | 315.088 | 0 | `[66,7,5,14]` |

No caso de quatro fios, o agregador reenumerou independentemente a bola de palavras, obteve 1.555 palavras e 469 classes pela ação de Artin, e confirmou as cardinalidades dos dez buckets: `[47,47,47,47,47,47,47,47,47,46]`. A soma dos dez certificados coincide com 469 elementos, 11.502 reescritas e 315.088 cortes.

### Ressalva de integridade dos shards

A auditoria do código identificou que a execução aprovada comparou as cardinalidades dos buckets, mas não comparou as identidades das listas processadas em cada shard. Portanto, a chave `all_469_representatives_partitioned_exactly_once` no certificado anterior é mais forte do que o teste efetivamente executado permite afirmar. A conclusão numérica e os testes algébricos por shard permanecem válidos, mas a verificação de partição ainda precisa ser fortalecida.

Foi preparada uma correção adicional: cada worker passará a registrar SHA-256 da lista ordenada de representantes que processou; o agregador recomputará independentemente os dez hashes e exigirá igualdade shard a shard. A próxima CI deverá validar essa versão antes da homologação final.

**Conclusão matemática provisória:** na bola de comprimento até quatro e na vizinhança de uma etapa definida acima, nenhuma das 593 classes teve melhoria segundo o perfil lexicográfico. Isto não demonstra otimalidade fora dessa vizinhança.

**Status:** cálculos e verificações algébricas executados com sucesso; homologação final da partição aguarda CI com comparação de hashes de representantes. Etapa 481 ainda bloqueada.


### Protocolo de identidade dos shards implementado

A correção foi incorporada à branch experimental nos commits `d09017e21b83f7ac766d7397c732efc780d9074b` e `6354846a690ef74ae32fc048470b8cb792518026`:
- cada worker calcula SHA-256 da serialização JSON canônica e ordenada da lista de representantes que processou;
- o agregador reenumera independentemente as classes, constrói os dez buckets esperados e compara os dez hashes, além das cardinalidades;
- a condição `all_469_representatives_partitioned_exactly_once` agora só pode ser verdadeira quando os hashes dos dez certificados coincidem com as listas independentes.

A execução intermediária `49560241450` foi cancelada pela política de concorrência ao chegar o commit seguinte. A execução atual da versão com hashes é **49560298313**, no HEAD `6354846a690ef74ae32fc048470b8cb792518026`; está em andamento, com os 12 trabalhos da matriz iniciados. O agregador será executado depois que as dependências terminarem.

A branch `main` continua em `e2aa89dafa53bcb55e5d94ffefb1287ce5b5b1ea`. **Não homologar ainda e não iniciar a Etapa 481** até a execução 49560298313 terminar com sucesso e o certificado agregado apresentar os dez hashes coincidentes.


## Homologação final — execução 49560298313

A execução GitHub Actions **49560298313** concluiu com sucesso em 15/12/2026, no commit de código `6354846a690ef74ae32fc048470b8cb792518026`. Todos os 13 trabalhos terminaram com `success`, incluindo a matriz de 2 e 3 fios, os dez shards de 4 fios e o agregador.

Os certificados finais foram baixados e inspecionados:
- 2 fios: 9 elementos, 38 reescritas equivalentes, 1.568 cortes, zero melhorias;
- 3 fios: 115 elementos, 1.636 reescritas equivalentes, 57.408 cortes, zero melhorias;
- 4 fios: 469 elementos, 11.502 reescritas equivalentes, 315.088 cortes, zero melhorias.

No certificado agregado de 4 fios, a recomputação independente percorreu 1.555 palavras, recuperou 469 representantes e comparou os dez hashes SHA-256 dos buckets com os hashes dos certificados dos workers. Os dez coincidiram, com cardinalidades `[47,47,47,47,47,47,47,47,47,46]`. As verificações `all_469_representatives_partitioned_exactly_once`, `all_raw_words_accounted_for`, `all_exact_artin_equalities_verified` e `all_closure_brackets_exactly_preserved` estão verdadeiras.

**Decisão:** Etapa 480 **HOMOLOGADA**. A conclusão é restrita à vizinhança de uma aplicação das famílias de reescritas especificadas, às palavras de comprimento até quatro e aos fios testados. Nenhuma melhoria foi encontrada; não se afirma otimalidade global nem exaustão de todas as palavras equivalentes.

A branch `main` permaneceu intocada em `e2aa89dafa53bcb55e5d94ffefb1287ce5b5b1ea`. A execução e os certificados estão disponíveis em https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49560298313.
