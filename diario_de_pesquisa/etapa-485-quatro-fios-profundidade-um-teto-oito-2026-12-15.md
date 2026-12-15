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
