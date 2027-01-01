# AH.7.563-C15 — recomputação dos padrões de estabilizadores com kernel corrigido

**Data:** 31/12/2026

## Motivação

A base anterior usada para M3 não era primitiva. AH.556 corrigiu a base e AH.557 recomputou as frequências por tamanho. Isso não basta para manter automaticamente as tabelas detalhadas de padrões de AH.547–548. Esta etapa reexecuta os verificadores originais com a base corrigida e remove a hipótese não demonstrada de que todos os cinco subgrupos abstratos de \((\mathbb Z/2)^2\) sejam realizados em cada modelo.

## Cadeia

AH.563 executa, nesta ordem:

1. AH.547 — padrões efetivamente realizados;
2. AH.548 — auditoria integrada de kernel, subgrupos e invariância sob mudança de levantamento;
3. AH.557 — frequências com kernel saturado;
4. AH.558 — transporte dos estabilizadores entre M2 e M3;
5. AH.562 — regressão do transporte central corrigido.

## Regra de interpretação

Os padrões são os que o cálculo efetivamente encontrar. Não se impõe que existam cinco padrões em cada modelo. Uma tabela anterior incompatível com a base corrigida deve ser substituída, não reinterpretada para preservar a conclusão antiga.

## Escopo

Mesmo com CI aprovada, os resultados descrevem apenas os estabilizadores no ansatz finito de classe dois e nos parâmetros que satisfazem as relações implementadas. Não constituem classificação de todas as extensões centrais, identificação automática com \(H^2\), nem conclusão sobre a classe de Whitehead.

## Resultados computacionais

A CI executada em `53062568293` (job `164310828034`) terminou com `success`, no commit `9d7ce2572117e457a546cb6490b29f918b7189b6`.

- As bases de kernel de M1, M2 e M3 passaram nos testes de posto e primitividade.
- Padrões realizados: cinco de cinco em cada modelo.
- Frequências por tamanho: M1 `{1: 88, 2: 36, 4: 4}`; M2 e M3 `{1: 24, 2: 36, 4: 4}`.
- Invariância sob mudanças centrais: 4096 verificações aprovadas.
- Transporte M2–M3: 64 estruturas transportadas, com igualdade dos subgrupos em coordenadas das bases corrigidas.
- A regressão integrada AH.562 também passou, incluindo a correção do termo central de ordenação.

## Homologação

**Homologada computacionalmente no escopo declarado:** a auditoria confirma os padrões e frequências no ansatz finito de classe dois, com kernel saturado corrigido. Não classifica todas as extensões centrais, não identifica o conjunto com `H²` e não determina a classe de Whitehead.
