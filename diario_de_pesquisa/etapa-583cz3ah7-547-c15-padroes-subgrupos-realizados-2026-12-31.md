# AH.7.547-C15 — padrões de subgrupos efetivamente realizados

**Data:** 31/12/2026

## Objetivo

Auditar quais dos cinco subgrupos abstratamente possíveis de F2² aparecem como projeção vetorial do estabilizador, para cada modelo M1, M2 e M3 e para cada tupla de parâmetros que satisfaz a auditoria exata de relações AH.531.

## Universo abstrato

Os cinco subgrupos de F2² são:
1. o trivial {(0,0)};
2. os três subgrupos de ordem dois, gerados respectivamente por (1,0), (0,1) e (1,1);
3. o grupo inteiro F2².

A estrutura de subgrupo foi estabelecida em AH.544. AH.547 não presume que todos esses padrões sejam realizados pelo ansatz.

## Auditoria

O verificador verificadores/ah7547_c15_realized_stabilizer_subgroups.py enumera as 2^11 tuplas binárias, retém somente as que satisfazem a auditoria de relações de AH.531 e calcula, para cada uma, os resíduos (m,n) módulo 2 que satisfazem centralidade e x phi(x)=1. Confirma que cada conjunto calculado é um dos cinco subgrupos abstratos e registra as frequências por modelo, além da união dos padrões realizados.

O script AH.546 também foi corrigido para remover uma quebra de linha literal que havia sido introduzida na instrução de importação; a versão corrigida está incluída nesta revisão. Assim, a execução CI de AH.546 deve ser reavaliada antes de se considerar aquela etapa homologada computacionalmente.

## Classificação

- **Demonstrado:** existem exatamente cinco subgrupos abstratos de F2².
- **Em auditoria computacional:** quais padrões e com que frequência aparecem no ansatz para M1, M2 e M3.
- **Não inferido:** que os padrões observados esgotem os estabilizadores de extensões fora do ansatz.
- **Em aberto:** classificação geral de extensões, identificação com classes de H² e classe de Whitehead em C15.

## Próximo passo

AH.548 deve revisar a cadeia AH.542–AH.547 como um bloco: confirmar as execuções CI, corrigir falhas de implementação e reconciliar contagens, antes de ampliar as conclusões matemáticas.
