# Etapa 583-CZ.3-AH.7.477 — auditoria de validade das trocas de base

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Motivação e correção metodológica

A revisão da AH.476 revelou que a enumeração AH.472 percorria ambas as orientações do par de componentes de (T-\{e,f\}), mas não verificava se a aresta inserida (g) reconectava os dois componentes de (T-f). Assim, parte das configurações contabilizadas como (T'=T-f+g) não produzia árvore geradora.

Para uma árvore (T), a condição necessária e suficiente é:
[
T-f+g\text{ é árvore}\iff g\text{ cruza o corte fundamental de }f\text{ em }T.
]
A verificação direta por conectividade é comparada a esse critério em todas as configurações.

## Contagens preliminares a auditar

A execução AH.476, que seleciona a orientação em que (e) liga (U) a (B) e (g) liga (W) a (B), encontrou:
- 828.696 trocas efetivamente válidas;
- 1.032.216 configurações adicionais na enumeração anterior que não devem ser chamadas de trocas de árvore;
- total anterior: 1.860.912 configurações.

Esses números ainda dependem da auditoria AH.477 e da CI verde.

## Consequência para resultados anteriores

- AH.471 trata duas trocas efetivas entre árvores minimizadoras e permanece independente desta falha.
- AH.472 e AH.473 precisam ter suas contagens reclassificadas: a enumeração anterior mistura trocas válidas e comparações de partições.
- AH.474 herda a mesma mistura de configurações.
- AH.475 verifica uma identidade de comparação de cortes nas 1.860.912 configurações, mas sua interpretação como identidade para trocas de árvores deve ser restrita ao subconjunto válido.
- AH.476 formula a redução por fronteiras brutas no subconjunto de trocas válidas.

## Artefatos

- Verificador: `scripts/verify_stage583cz3ah7_477_exchange_validity_audit.py`
- Testes: `scripts/tests/test_stage583cz3ah7_477_exchange_validity_audit.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-477.yml`

## Estado epistemológico

A descoberta é uma correção de escopo e contagem, não uma refutação dos lemas abstratos de troca de base. Não declarar AH.477 homologada até cálculo, artefato e testes passarem.


## Resultado e homologação

**Homologada** na CI `50114566300`: 8.712 árvores geradoras produziram 1.860.912 configurações candidatas. A auditoria direta classificou **828.696 trocas que preservam árvore** e **1.032.216 candidatas desconectadas**. Em todas as 1.032.216 inválidas, a aresta inserida conecta a mesma componente de (T-f) que já contém a aresta retida, deixando a outra componente isolada. A condição de conectividade foi equivalente, em todas as configurações, a (g) cruzar o corte fundamental de (f) em (T). Artefato `ah477-exchange-validity-audit` publicado e testes aprovados.

A fração de trocas válidas no conjunto de configurações enumeradas é exatamente (828696/1860912\), aproximadamente 44,53%. Isso é uma razão do censo finito, não uma probabilidade amostral.
