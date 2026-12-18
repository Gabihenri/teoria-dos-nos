# AH.7.634 — testes de invariância local por reindexação

**Data:** 17/12/2026  
**Base:** AH.7.630–633.

## 1. Auditoria do código

A inspeção confirmou uma distinção de escopo:
- as rotinas locais `_forward_dart_at_crossings` e `_oriented_crossing_sign` usam os rótulos de strand apenas como identificadores e não exigem literalmente A/B/C;
- o validador estrutural `_inspect` e `validate_planar_r3` ainda usam A/B/C como convenção fixa do certificado;
- portanto, a invariância local por renomeação não implica que o certificado completo seja aceito com qualquer alfabeto de labels.

## 2. Testes adicionados

Foram acrescentados três testes em `tests/test_verify_r3_planar_embedding.py`:
1. rotação cíclica da lista de quatro darts de um crossing, sem inverter a orientação do plano, preserva o sinal local;
2. permutar a ordem de armazenamento de crossings, portos, mapas, rotações e pares de arestas não altera o sinal local;
3. renomear strands A/B/C para X/Y/Z e crossings vAB/vAC/vBC para qXY/qXZ/qYZ preserva o sinal local calculado.

Os testes tratam apenas da rotina local de sinal e da extração dos darts orientados. Não afirmam que `validate_planar_r3` já aceita labels arbitrários.

## 3. Estado de execução

Commit dos testes: `7679d10eaf8a3ec38b7de062f02f20deb2cff267`.

A consulta de execuções GitHub Actions para esse commit não retornou uma execução associada, mesmo após repetição. Portanto, os três novos testes estão **adicionados, mas ainda não executados/CI não confirmada**. Não se declara aprovação nesta etapa.

A execução anterior AH.7.633 (run `50201335678`) aprovou a versão que continha os testes anteriores, não estes três novos casos.

## 4. Conclusões

A regra local de sinal está formulada sem dependência semântica dos nomes A/B/C; a suíte agora contém casos explícitos para testar essa invariância. A arquitetura do validador completo ainda codifica A/B/C como vocabulário fixo, o que deve ser tratado separadamente caso se queira generalizar os certificados.

Próxima etapa:
- obter execução real dos três testes recém-adicionados;
- generalizar `_inspect` e `validate_planar_r3` para derivar as três labels a partir dos dados, ou documentar A/B/C como parte deliberada do formato do certificado;
- testar permutações globais coerentes de strands, crossings e portos em certificados completos.

G2 permanece **não homologada nem refutada**.
