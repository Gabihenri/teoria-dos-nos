# AH.7.634 — testes de invariância local por reindexação

**Data:** 17/12/2026  
**Base:** AH.7.630–633.

## 1. Auditoria do código

A auditoria identificou e corrigiu a dependência rígida dos nomes A/B/C no validador completo. `_inspect` agora deriva as três strands a partir de `strand_by_port`, constrói os três pares de crossing por combinações dessas labels e valida os caminhos para cada label detectada. `validate_planar_r3` verifica `height_order` contra o conjunto de labels efetivamente declarado e percorre todas elas. Os nomes dos crossings continuam identificadores livres, desde que sejam usados consistentemente.

## 2. Testes adicionados

Foram acrescentados quatro testes em `tests/test_verify_r3_planar_embedding.py`:
1. rotação cíclica da lista de quatro darts de um crossing, sem inverter a orientação do plano, preserva o sinal local;
2. permutar a ordem de armazenamento de crossings, portos, mapas, rotações e pares de arestas não altera o sinal local;
3. renomear strands A/B/C para X/Y/Z e crossings vAB/vAC/vBC para qXY/qXZ/qYZ preserva o sinal local calculado;
4. o certificado completo renomeado, incluindo before/after, altura, over-strands e identificadores de crossings, é aceito pelo validador generalizado.

## 3. Estado de execução

Commits: testes locais AH.7.634 `7679d10eaf8a3ec38b7de062f02f20deb2cff267`; generalização do validador `ec713f40108fc8475100ea990184a24c43a1efef`; teste de certificado completo `09b28716b6757e1ecfc4c0eb62e71506a765c081`.

A consulta de execuções GitHub Actions para o commit final `09b28716b6757e1ecfc4c0eb62e71506a765c081` não retornou uma execução associada. O workflow dedicado declara gatilhos `push` e `pull_request` para os caminhos alterados, mas a execução ainda não foi observada. Assim, os quatro testes novos e a generalização estão **publicados, porém sem execução/CI confirmada**. A aprovação AH.7.633 (run `50201335678`) antecede estas mudanças e não as cobre.

## 4. Conclusões

O validador completo deixou de exigir literalmente A/B/C. A aceitação de um certificado integralmente renomeado está agora especificada por teste, mas aguarda execução automatizada. A alteração generaliza o formato dos identificadores; não altera as hipóteses geométricas do lema de sinal.

Próxima etapa:
- obter execução real dos quatro testes recém-adicionados e confirmar CI;
- ampliar a transformação de renomeação para permutar também os IDs dos portos e darts, sem alterar incidências;
- auditar a invariância de `height_order` e os efeitos de permutações de orientação em certificados completos.

G2 permanece **não homologada nem refutada**.

## 5. AH.7.635 — renomeação integral de portos e darts

Foi acrescentado um quinto teste que transforma simultaneamente:
- labels das strands: A/B/C → omega/beta/alpha;
- IDs dos crossings: vAB/vAC/vBC → cross_9/cross_2/cross_7;
- IDs dos seis portos;
- IDs dos 18 darts;
- ordem de armazenamento dos crossings, portos, mapas, rotações e pares de arestas.

A transformação preserva as rotações locais, a orientação dos portos, as incidências e a ordem de alturas. O teste exige que validate_planar_r3 aceite o certificado transformado completo.

Commit do teste: 3f2f32a65abb587f75a252fca869543c781dc9d1.

A consulta GitHub Actions por esse SHA não retornou execução associada. Portanto, este quinto teste está publicado, mas não executado/CI confirmada. A transformação foi especificada no teste; ainda não há resultado de execução que permita declarar a invariância empiricamente aprovada.

**Limite:** renomear identificadores não é o mesmo que inverter a orientação de uma strand ou espelhar o plano. Essas operações alteram dados geométricos/orientados e exigem testes separados. G2 permanece não homologada nem refutada.
