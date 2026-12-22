# AH.7.703 — regra conservadora de consistência entre certificados geométricos

**Data:** 22/12/2026  
**Branch:** main

## Motivação

A auditoria agregada AH.702 reunia resultados de volume, SAT e viabilidade baricêntrica. A revisão identificou dois requisitos de segurança lógica: um resultado contraditório entre métodos não pode ser certificado, e erros de não degenerescência precisam aparecer explicitamente no relatório agregado.

## Regra para pares disjuntos

Para tetraedros combinatoriamente disjuntos, definimos:
- (S): existe eixo SAT com separação estrita;
- (B): o sistema baricêntrico exato encontrou interseção.

A certificação conservadora exige (Sland
eg B). Se ambos afirmarem separação e interseção, há contradição e o par é rejeitado. Se o sistema baricêntrico não encontra interseção, mas não há eixo SAT estrito, o par permanece inconclusivo nesta camada, em vez de ser promovido.

Essa regra pode ser mais conservadora que a decisão isolada de inviabilidade baricêntrica, mas exige concordância entre os dois mecanismos de verificação.

## Agregação de falhas

O agregador AH.702 agora inclui explicitamente os erros do auditor de volumes dos tetraedros. Assim, células degeneradas não apenas reduzem um indicador booleano: a causa aparece no campo de erros do relatório.

## Testes

Adicionados:
- tabela-verdade da regra de concordância SAT/baricêntrica;
- caso de tetraedros degenerados que verifica propagação do erro ao agregado.

Arquivos atualizados:
- `scripts/audit_join_ball_pair_inventory.py`;
- `scripts/audit_join_ball_geometric_realization.py`;
- `scripts/tests/test_join_ball_pair_inventory.py`;
- `scripts/tests/test_join_ball_geometric_realization.py`;
- workflow de CI.

## Limites

A regra reduz o risco de falso positivo por discordância entre certificados, mas não substitui uma prova independente de correção dos algoritmos SAT e baricêntrico. A auditoria continua condicionada às coordenadas racionais fornecidas. Nenhuma isotopia ambiente R1 é construída nesta etapa; G2 permanece não homologada.

## CI

CI **Verify oriented tangle transcription**, execução `51074373179`, job `157702875381`: `Ran 187 tests in 33.599s`, `OK`, conclusão `success`.
