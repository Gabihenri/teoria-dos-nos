# Revisão adversarial do certificado planar de RII — 17/12/2026

## Objetivo

Antes de usar o verificador combinatório de bigons para transcrever as reduções G1 em `L=3`, revisar se um certificado positivo realmente identifica um bigon pertencente ao par de crossings candidato, e não apenas algum bigon existente em outra parte do mapa planar.

## Falha encontrada

Em `scripts/verify_planar_rii_bigon.py`, a validação anterior procurava qualquer face de comprimento dois no sistema de rotação. A condição adicional `all(edge_map[d] in darts for d in f)` era tautológica: todos os darts de uma face já pertencem ao conjunto de darts. Portanto, um bigon de dois crossings não relacionados poderia satisfazer a etapa final mesmo que o par candidato A/B não delimitasse a face de duas arestas.

A validação prévia de que A e B compartilham duas arestas era necessária, mas não suficiente: as duas arestas poderiam não ser adjacentes na rotação planar e, assim, não formar um bigon vazio entre A e B.

## Correção implementada

A etapa final agora constrói `vertex_by_dart` e aceita a face de comprimento dois somente quando:

1. os dois darts da face pertencem, um a cada, aos crossings candidatos A e B;
2. a aresta emparelhada a cada dart liga diretamente A a B;
3. a face tem comprimento exatamente dois.

Foi removido também o import não utilizado `Counter`.

## Regressão adicionada

Novo teste `test_rejects_unrelated_two_edge_face` em `scripts/tests/test_planar_rii_bigon.py`:

- mantém duas arestas entre A e B;
- altera a rotação em B para que essas arestas não delimitem uma face de duas arestas;
- adiciona em outra região um bigon válido entre C e D;
- exige que o verificador rejeite o certificado A/B, apesar do bigon C/D existente.

Os seis testes anteriores foram preservados; o conjunto passa a conter sete casos. A expectativa lógica do novo teste foi conferida diretamente pela decomposição das faces da rotação combinatória: o mapa de teste tem uma face C/D de comprimento dois, mas nenhuma face A/B de comprimento dois.

## Estado de validação

- Código atualizado no branch `main`.
- Teste de regressão adicionado.
- O commit foi consultado quanto a status e execuções Actions: não há status reportado nem workflow run associado ao evento push ou pull_request. Portanto, **não declarar CI aprovada nem execução de testes no GitHub**.
- A alteração fortalece apenas a validação de certificados fornecidos. Não cria nem valida uma transcrição dos diagramas de Carmi–Cohen.

## Consequência para G1 / L=3

A transcrição independente ainda não pode ser preenchida a partir das figuras extraídas como imagens esquemáticas. Para cada RII de G1 será necessário fornecer, a partir da figura-fonte, o par de crossings, os dois darts que formam cada lado, a rotação cíclica, os strands opostos, o overstrand e os sinais. O verificador corrigido pode então testar a consistência combinatória dessa entrada; não pode decidir se a entrada representa fielmente a figura do artigo.

**Decisão:** manter G1 e G4 pendentes. A correção remove um falso positivo possível do instrumento de auditoria; não é evidência contra a Proposition 5.12 nem prova a favor dela.
