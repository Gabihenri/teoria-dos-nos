# AH.7.707 — auditoria das interseções iguais ao simplex compartilhado

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Auditar separadamente os pares de tetraedros que compartilham uma face, aresta ou vértice. A condição geométrica exigida é que a interseção dos dois tetraedros seja exatamente o simplex gerado pelos vértices combinatoriamente compartilhados.

## Critério

Para cada par com conjunto compartilhado (S), a auditoria compara os pontos extremos exatos da interseção geométrica com os pontos correspondentes aos vértices de (S). Exige igualdade dos conjuntos:
[
operatorname{Vert}(T_icap T_j)={p_v:vin S}.
]
Como tetraedros e seus simplexes são convexos, e o simplex compartilhado já está contido em ambos, a igualdade dos conjuntos de vértices extremos certifica a igualdade das interseções, desde que a enumeração baricêntrica dos extremos seja completa.

A auditoria registra contagens separadas para pares de face, aresta e vértice e preserva qualquer caso não certificado como erro.

## Implementação

Criados:
- `scripts/audit_join_ball_shared_simplex_intersections.py`
- `scripts/tests/test_join_ball_shared_simplex_intersections.py`

Integrado ao agregador:
- `scripts/audit_join_ball_geometric_realization.py`

O indicador agregado de realização embutida agora depende também da aprovação desta auditoria. Workflow atualizado.

## Limites

A etapa usa a enumeração baricêntrica exata existente. A prova de completude dessa enumeração requer que o sistema de igualdades seja tratado como um poliedro racional e que todos os vértices de sua região factível sejam capturados; a enumeração de bases de tamanho cinco pressupõe posto suficiente. Casos degenerados de posto reduzido podem exigir uma enumeração de bases de tamanho variável ou um método independente de poliedros. Portanto, a igualdade observada em testes não deve ser generalizada sem essa hipótese. A etapa não prova a isotopia ambiente R1. G2 permanece não homologada.

## CI

CI Verify oriented tangle transcription, execução 51076533769, job 157710302698: Ran 191 tests in 46.998s, OK, conclusão success.


## Revisão crítica posterior

A execução ampliada da CI 51078045898 incluiu pela primeira vez o teste dedicado desta auditoria. O teste positivo falhou: a geometria usada como fixture produz pares cuja interseção tem extremos fora do simplex compartilhado. Portanto, a fixture não é um embedding geométrico do complexo combinatório.

A falha foi preservada como descoberta, e o teste foi alterado para exigir que a auditoria rejeite explicitamente essa configuração inválida. A AH.707 não deve ser interpretada como certificação positiva da realização concreta. A existência de uma realização espacial PL injetiva permanece em aberto. A aprovação anterior de 191 testes não executava este módulo dedicado e não valida essa alegação.
