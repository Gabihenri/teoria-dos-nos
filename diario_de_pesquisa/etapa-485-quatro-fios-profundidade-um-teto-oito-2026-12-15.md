# Etapa 485 — quatro fios: vizinhança de Artin com profundidade um e teto oito

Data: 2026-12-15

## Motivação

A Etapa 484 fechou a busca limitada para dois e três fios. A extensão direta para quatro fios aumenta o conjunto de raízes: a Etapa 478 contou 1.555 palavras brutas na bola de comprimento quatro e 469 elementos distintos de trança pela ação fiel de Artin. O código da Etapa 484 restringia explicitamente a largura a dois e três fios.

## Pergunta

Ao permitir um passo de reescrita da apresentação completa de Artin, incluindo inserção/cancelamento livre, comutação distante e Yang–Baxter positiva/inversa em contextos, aparece melhoria estrita do perfil DP para os 469 representantes canônicos de quatro fios?

## Protocolo

- Quatro fios, geradores sigma_1, sigma_2, sigma_3.
- Raízes shortlex da bola de palavras de comprimento até quatro, deduplicadas pela ação fiel de Artin em F_4.
- Profundidade BFS 1.
- Comprimento intermediário máximo 8.
- 64 shards determinísticos, com distribuição round-robin dos 469 representantes.
- Verificação de cada aresta pela ação fiel de Artin.
- Verificação exata de preservação do bracket do fecho para todos os cortes cíclicos.
- Comparação do perfil canônico com o melhor perfil encontrado na vizinhança limitada.

## Base conhecida

A Etapa 478 registrou 1.555 palavras brutas, 469 elementos distintos de trança para quatro fios e 10.912 avaliações DP para a estratégia de representantes canônicos. O perfil de referência para quatro fios foi [66, 7, 5, 14]. O certificado da Etapa 470 fornece a palavra-base adversarial de quatro fios, com 16 cruzamentos.

## Critério de interpretação

Um resultado sem melhorias será válido somente para a vizinhança de um passo, teto oito, quatro fios e raízes shortlex até comprimento quatro. Não será uma busca completa da apresentação, nem prova de otimalidade global. A profundidade foi deliberadamente limitada a um para medir custo e viabilidade antes de considerar uma segunda camada.

## Implementação

- Script: scripts/borromean_stage485_artin_presentation_four_strands.py
- Workflow: .github/workflows/borromean-stage485-four-strand.yml
- Branch: stage485-four-strand-depth-one-length-eight
- 64 shards independentes; timeout de 120 minutos por job; sem cancelamento automático de execuções em andamento.

## Estado inicial

Script e workflow publicados na branch experimental. A execução será homologada somente após 64/64 jobs, inspeção dos certificados e reprodução independente da partição/hash. A branch main não será modificada.


## Auditoria parcial — 20 dos 64 shards (15/12/2026)

Os primeiros 20 certificados disponíveis foram baixados e inspecionados. A reprodução independente em Python da ação de Artin em F_4 gerou as 1.555 palavras brutas de comprimento até quatro e recuperou exatamente 469 representantes distintos. Para cada um dos 20 shards auditados, a partição round-robin e o SHA-256 da lista de representantes coincidiram com o certificado. Também regenerei independentemente as vizinhanças de um passo e reproduzi a contagem de extremos/transições.

| Quantidade agregada nos 20 shards | Resultado |
|---|---:|
| Representantes processados | 149 |
| Extremos não triviais somados por raiz | 3.607 |
| Transições dirigidas | 3.607 |
| Inserções podadas pelo teto | 0 |
| Cortes cíclicos perfilados | 98.724 |
| Avaliações DP exatas | 102.176 |
| Melhorias estritas | 0 |

Todos os 20 certificados têm os cinco controles internos verdadeiros, hashes de representantes reproduzidos e perfil canônico igual ao perfil na vizinhança limitada: (66, 7, 5, 14). Não houve divergência nos dados auditados.

**Observação sobre o teto:** como as raízes têm comprimento máximo quatro e uma inserção de par inverso aumenta o comprimento em dois, todas as inserções de um passo chegam no máximo a comprimento seis. Portanto, o teto oito não poda nenhuma inserção nesta etapa de profundidade um; isso é confirmado pela contagem zero de podas. A busca de um passo inclui integralmente as operações locais especificadas, mas não fecha equivalências por sequências de dois ou mais passos.

A auditoria permanece parcial: 20/64 shards. Não inferir ainda resultado agregado dos 469 representantes nem otimalidade global.


## Segunda auditoria parcial — 40 dos 64 shards

A execução avançou para 40/64 shards concluídos. Foram baixados e auditados todos os 40 certificados disponíveis neste ponto. A enumeração independente dos representantes de quatro fios reproduziu os hashes de todos os shards, e a geração independente das vizinhanças de um passo reproduziu as contagens de extremos e transições.

| Quantidade agregada nos 40 shards | Resultado |
|---|---:|
| Representantes processados | 293 |
| Extremos não triviais somados por raiz | 7.152 |
| Transições dirigidas | 7.152 |
| Inserções podadas pelo teto | 0 |
| Cortes cíclicos perfilados | 195.838 |
| Avaliações DP exatas | 202.644 |
| Melhorias estritas | 0 |

Os 40 certificados passaram em todos os controles; 40/40 hashes de representantes foram reproduzidos independentemente. Todos reportam o mesmo perfil canônico e de vizinhança limitada: (66, 7, 5, 14).

O teto oito continua não vinculante para a vizinhança de um passo: raízes de comprimento até quatro podem receber inserções de comprimento dois, chegando no máximo a seis. O resultado parcial não cobre os 176 representantes ainda não processados e não constitui prova de otimalidade global.


## Fechamento da Etapa 485 — 64/64 shards auditados

A execução [GitHub Actions #49574196427](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49574196427) terminou com sucesso: 64/64 jobs concluídos, 64 sucessos e nenhuma falha. Os 64 artefatos foram baixados e inspecionados.

A auditoria independente refez a enumeração das 1.555 palavras brutas da bola de comprimento quatro em B_4, recuperou 469 representantes distintos pela ação fiel de Artin em F_4 e reproduziu os 64 hashes SHA-256 de partição. Além disso, regenerou de forma independente a vizinhança de um passo para cada raiz e reproduziu exatamente os 11.502 extremos/transições certificados.

### Totais finais

| Métrica | Resultado |
|---|---:|
| Representantes processados | 469 |
| Extremos não triviais somados por raiz | 11.502 |
| Transições dirigidas | 11.502 |
| Inserções podadas pelo teto | 0 |
| Cortes cíclicos perfilados | 315.088 |
| Avaliações DP exatas | 326.000 |
| Raízes com melhoria estrita | 0 |
| Shards com certificados válidos e hash reproduzido | 64/64 |

Em todos os 64 certificados, os cinco controles internos passaram; o hash da partição foi reproduzido independentemente; e os perfis canônico e da vizinhança limitada coincidiram em **(66, 7, 5, 14)**.

### Interpretação matemática e limite

O resultado fecha a busca de **um passo** para todos os 469 representantes de quatro fios, considerando cancelamento/inserção de pares inversos, comutação distante e relações de Yang–Baxter positiva e inversa em todos os contextos locais. Nenhuma dessas operações produziu melhoria estrita do perfil.

O teto oito não é ativo nesta profundidade: cada raiz tem comprimento no máximo quatro e uma inserção de par inverso chega no máximo a seis. Assim, nenhuma inserção admissível de um passo foi podada. O resultado é completo para a vizinhança local de um passo definida no protocolo, mas não para sequências de dois ou mais passos, conjugação geral, movimentos de Markov ou otimalidade global.

**Etapa 485 concluída e auditada no escopo declarado.** A branch main permaneceu inalterada; a atualização documental foi feita apenas na branch experimental.
