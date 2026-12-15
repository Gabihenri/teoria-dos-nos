# Etapa 486 — piloto de profundidade dois para quatro fios

Data: 2026-12-15

## Motivação

A Etapa 485 foi concluída para os 469 representantes de B_4 na bola de palavras de comprimento quatro. A vizinhança de um passo não produziu melhoria estrita do perfil (66, 7, 5, 14). A etapa seguinte investiga se sequências de dois movimentos locais podem produzir melhoria, sem ampliar prematuramente a execução para todos os representantes.

## Protocolo do piloto

- Quatro fios; mesmos 469 representantes shortlex deduplicados pela ação fiel de Artin.
- Executar profundidade BFS 2 para o shard 0 de 64 (aproximadamente 7–8 raízes).
- Teto de comprimento intermediário 8.
- Mesmos movimentos locais da apresentação de Artin, em contextos arbitrários: cancelamento/inserção de pares inversos, comutação distante e Yang–Baxter positiva/inversa.
- Cada aresta é verificada pela ação fiel de Artin.
- Cada corte cíclico deve preservar exatamente o polinômio do bracket do fecho.
- Medir expansão de estados, transições, podas, cortes, avaliações DP, memória operacional indireta e tempo de execução reportado pelo CI.

## Critério para escalar

Não disparar automaticamente 64 shards de profundidade dois. Primeiro inspecionar o certificado e os tempos do piloto. Escalar somente se a expansão e o custo por raiz permitirem estimativa razoável dentro do timeout de 120 minutos por job. O piloto também deve confirmar se há alguma melhoria estrita; ausência de melhoria em um shard não permite conclusão sobre os demais.

## Estado

- Branch: stage486-four-strand-depth-two-pilot
- Script: scripts/borromean_stage486_artin_presentation_four_strands_depth_two.py
- Workflow: .github/workflows/borromean-stage486-depth-two-pilot.yml
- Escopo inicial: shard 0/64, profundidade 2, teto 8.
- A branch main permanece inalterada.


## Auditoria independente preliminar da expansão BFS

Antes da disponibilização do artefato do GitHub Actions, foi reproduzida localmente a vizinhança combinatória do shard 0 usando a função de movimentos já auditada na Etapa 485 e a mesma partição round-robin dos 469 representantes. Em seguida, a implementação foi alinhada linha a linha com `presentation_neighbors` e `bounded_neighborhood` da Etapa 486, incluindo o filtro de igualdade pela ação fiel de Artin.

Resultados reproduzidos para as oito raízes do shard 0:

| Métrica | Profundidade 1 | Profundidade 2 |
|---|---:|---:|
| Estados novos na camada 1 | 179 | 179 |
| Estados novos na camada 2 | — | 3.566 |
| Estados não triviais distintos somados por raiz | 179 | 3.745 |
| Transições dirigidas geradas | 179 | 6.540 |
| Inserções podadas pelo teto | 0 | 0 |

A geração/deduplicação das duas camadas levou aproximadamente 0,17 s na reprodução local. Esse tempo não inclui os cálculos dos perfis cíclicos nem a programação dinâmica exata, portanto não estima a duração integral do job.

A expansão da segunda camada é cerca de 19,9 vezes o total de estados da primeira camada, no shard analisado. Isso justifica manter a execução restrita ao piloto até obter as métricas algébricas e o certificado do CI.

**Status epistemológico:** reprodução independente preliminar da expansão combinatória; ainda não é validação do certificado Stage 486, nem auditoria das avaliações DP, da preservação dos brackets em todos os cortes ou do resultado de melhoria do objetivo. Não extrapolar para os outros 63 shards.



## Revisão estática independente da instrumentação — 15/12/2026

Foi feita leitura direta do script Stage 486 e de suas dependências Stage 480, 477 e 466, sem alterar os arquivos executáveis enquanto o workflow está em andamento.

### Controles confirmados por inspeção

- A vizinhança BFS é construída com cancelamento e inserção de pares inversos, comutação distante e relator de Yang–Baxter positivo/negativo em contextos arbitrários.
- Cada candidato gerado é filtrado por igualdade da ação de Artin; os endpoints finais são novamente comparados com a assinatura da raiz.
- profile_best constrói o conjugado u · base · u⁻¹, calcula todas as rotações cíclicas distintas da palavra e verifica, por igualdade simbólica exata, o bracket do fecho contra o polinômio-base.
- O cache usa a classe de rotação cíclica completa como chave; portanto, o reaproveitamento evita DP repetida apenas para palavras ciclicamente idênticas.
- exact_profile_dp_evaluations agrega o número efetivo de chamadas run_profile reportadas por profile_best, incluindo as avaliações de referência; esse contador é distinto do número de candidatos e do número de cortes percorridos na comparação.

### Ressalva de instrumentação identificada

O campo candidate_cyclic_cuts_profiled é incrementado por word_length retornado para cada candidato, isto é, pela soma dos comprimentos das palavras conjugadas candidatas. Ele **não** conta literalmente as rotações distintas que acionaram DP: rotações repetidas podem ser eliminadas pelo cache e cada candidato também compara rotações já armazenadas. Além disso, a contagem não adiciona explicitamente os cortes dos perfis de referência. Portanto, o nome do campo superestima/representa de forma ambígua o número de cortes efetivamente calculados e não deve ser interpretado como total de DP ou total de rotações únicas.

A métrica confiável para chamadas efetivas à DP é exact_profile_dp_evaluations, sujeita à auditoria independente do certificado e da execução. O campo candidate_cyclic_cuts_profiled deve ser tratado como soma de comprimentos dos candidatos, não como contagem de cortes efetivamente perfilados. Não modificar o código durante a execução; se o piloto terminar, corrigir a nomenclatura/instrumentação em uma revisão subsequente e manter o certificado original rastreável.

### Estado do workflow na consulta

- Run #49575343193: in_progress.
- Job #152651724556: etapa de busca em andamento; upload pendente.
- Nenhum artefato disponível.
- A API continua sem atualização de updated_at desde 15:24:11Z; endpoint de logs retorna BlobNotFound, o que não determina por si só falha ou travamento.
- main permanece em e2aa89dafa53bcb55e5d94ffefb1287ce5b5b1ea.

Esta revisão é estática; não equivale à validação do certificado, à reprodução integral do DP ou à conclusão do piloto.


## Segunda verificação operacional e limites dos indicadores — 15/12/2026

Nova consulta ao GitHub Actions confirmou que o run #49575343193 permanece `in_progress`, com a etapa principal de busca ainda ativa, upload pendente e nenhum artefato publicado. O `updated_at` da execução não avançou desde 15:24:11Z. A tentativa de obter logs do job #152651724556 voltou a responder `BlobNotFound`; não há base para concluir que o processo falhou ou travou. A execução está dentro do timeout configurado de 120 minutos.

A leitura do script também estabelece limites adicionais para a interpretação do futuro JSON:

1. O certificado não registra duração, memória de pico nem tempo por raiz. Essas grandezas não podem ser inferidas do contador de avaliações DP.
2. Os campos `all_rewrite_edges_checked_by_faithful_artin_action`, `all_endpoints_equal_to_root_by_faithful_artin_action` e `all_closure_brackets_exactly_preserved` são gravados como `True` no objeto de caso. A evidência efetiva reside nos filtros/asserts executados durante a geração e o perfilamento, não no valor booleano isolado.
3. O controle `all_raw_words_accounted_for` testa apenas `raw >= number_of_distinct_representatives`; ele não substitui a reprodução independente da enumeração nem a comparação do hash do shard.
4. O `exact_profile_dp_evaluations` conta chamadas `run_profile` não atendidas pelo cache, incluindo perfis-base; deve ser reconciliado com a contagem independente de classes cíclicas únicas e não deve ser confundido com cortes percorridos.

Decisão operacional mantida: não cancelar, não duplicar e não ampliar para os 63 shards restantes. Após a conclusão, auditar o JSON, a saída do job quando disponível, o hash/partição das raízes, a BFS e as verificações algébricas; se logs continuarem indisponíveis, declarar explicitamente essa limitação. Branch `main` preservada.


## Verificação matemática da lista de relatores — 15/12/2026

Foi conferido o conjunto de movimentos implementado em `presentation_neighbors` contra a apresentação padrão de Artin de B_4:

- cancelamento/inserção de `sigma_i^eps sigma_i^(-eps)` cobre as relações de inverso;
- comutação de geradores adjacentes na palavra quando `|i-j|>1`, com sinais arbitrários, cobre as relações de comutação distante e suas inversas;
- a substituição de triplas `sigma_i^eps sigma_(i+1)^eps sigma_i^eps` pela tripla alternada, para `eps=+1` e `eps=-1`, cobre a relação de Yang–Baxter e sua inversa (a relação negativa é a inversa da palavra relatora positiva).

Assim, a função enumera as aplicações de um único relator/inverso da apresentação padrão, mais cancelamentos/inserções livres, em todos os contextos de palavra. A filtragem pela ação fiel de Artin remove candidatos que não representam o mesmo elemento. Isso sustenta a descrição de “vizinhança de profundidade finita na apresentação”, mas não significa que a BFS de profundidade 2 percorra a classe completa: sequências maiores que dois movimentos continuam fora do escopo.

A consulta operacional mais recente ainda mostra run #49575343193 em `in_progress`, etapa de busca ativa, upload pendente e sem artefato. `updated_at` continua em 15:24:11Z; os logs do job seguem indisponíveis (`BlobNotFound`). Não foi obtida evidência nova de conclusão, falha ou travamento. Nenhum workflow adicional foi iniciado e `main` continua preservada.

Esta verificação é uma revisão matemática do conjunto de relatores e do escopo de busca, não uma auditoria dos resultados numéricos do piloto.


## Análise estática adicional do custo de perfilamento — 15/12/2026

A inspeção de `profile_best` e do certificado-fonte Stage470 esclarece o principal custo potencial do piloto:

- A palavra-base de quatro fios tem 16 cruzamentos.
- Para um representante-raiz de comprimento até 4 e um endpoint de vizinhança com comprimento intermediário até 8, a palavra conjugada `u · base · u⁻¹` tem comprimento máximo `2·8 + 16 = 32`.
- `profile_best` constrói o conjunto de rotações cíclicas distintas e executa `run_profile` uma vez por rotação ainda não presente no cache. Portanto, cada candidato pode exigir no máximo 32 avaliações DP novas, mas o total real depende fortemente das colisões no cache global do shard.
- Com 3.745 endpoints somados por raiz na reprodução BFS preliminar do shard 0, o limite bruto grosseiro seria 119.840 perfis para endpoints, antes de considerar cache e avaliações de baseline. Isso é um teto combinatório conservador, não uma previsão de tempo nem uma contagem observada.
- O campo `candidate_cyclic_cuts_profiled` não mede essas avaliações: o código soma `word_length` para cada candidato, mesmo quando o cache evita DP. O campo `exact_profile_dp_evaluations` conta efetivamente as avaliações DP reportadas por `profile_best`, incluindo baselines.

A consequência operacional é manter o piloto único e não lançar os outros 63 shards antes de conhecer `exact_profile_dp_evaluations`, o tamanho do cache e o tempo real. Se o piloto terminar com custo alto, a próxima otimização deve preservar o cálculo exato e reduzir redundância de rotações/classes cíclicas, não reduzir silenciosamente a cobertura da busca.

Esta é uma estimativa estática derivada do código e dos limites do protocolo. Nenhuma métrica de tempo ou memória do job foi observada até agora.
