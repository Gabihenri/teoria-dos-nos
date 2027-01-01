# AH.7.548-C15 — auditoria integrada dos núcleos e estabilizadores

**Data:** 31/12/2026

## Objetivo

Consolidar a cadeia AH.542–AH.547 em um único teste reprodutível, cruzando os núcleos inteiros de I+H, os subgrupos projetados dos estabilizadores e a ação das mudanças centrais de levantamento.

## Resultados computacionais já reproduzidos

A execução local do verificador AH.547, com os módulos AH.531 e AH.544, produziu:

| Modelo | Tuplas que passam AH.531 | Trivial | Cada subgrupo de ordem 2 | Grupo inteiro |
|---|---:|---:|---:|---:|
| M1 | 128 | 88 | 12 | 4 |
| M2 | 64 | 24 | 12 | 4 |
| M3 | 64 | 24 | 12 | 4 |

Em cada modelo, os cinco subgrupos de F2² aparecem. A soma das frequências coincide com o total de tuplas admissíveis em cada modelo.

Esses números são frequências de parâmetros no ansatz finito, não probabilidades, não números de classes de extensões e não dimensões de grupos de cohomologia.

## Verificador integrado

O arquivo `verificadores/ah7548_c15_integrated_kernel_stabilizer_audit.py` cruza:
1. bases inteiras de ker(I+H), anulação por I+H, posto 2 e primitividade;
2. admissibilidade das tuplas segundo a auditoria de relações AH.531;
3. fechamento dos conjuntos projetados e ocorrência dos cinco subgrupos em cada modelo;
4. invariância dos estabilizadores completos sob os 16 levantamentos centrais.

## Classificação e ressalvas

- **Demonstrado por álgebra linear inteira:** as bases listadas em AH.542 anulam I+H; o teste de posto e primitividade é verificado exatamente.
- **Reproduzido computacionalmente:** as frequências de AH.547 acima, por enumeração exaustiva das 2¹¹ tuplas em cada modelo.
- **Escopo limitado:** a enumeração cobre somente o ansatz de classe dois e a condição de relações implementada em AH.531.
- **Não demonstrado:** que o ansatz esgote todas as extensões centrais de C15, que os padrões correspondam a classes distintas de H², ou que a classe de Whitehead esteja determinada.

## Próximo passo

AH.549 deve auditar a dependência das frequências em relação à apresentação e às escolhas de base do núcleo, distinguindo invariantes intrínsecos de artefatos de parametrização.
