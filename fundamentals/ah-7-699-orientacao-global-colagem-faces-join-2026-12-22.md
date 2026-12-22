# AH.7.699 — orientação global e colagem coerente das faces do complexo join

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Complementar a auditoria par a par com uma verificação global da orientação dos tetraedros e da incidência de suas faces triangulares, nos complexos fonte e alvo.

## Método

Para cada tetraedro, calculamos o determinante orientado exato
[
\det(v_1-v_0,v_2-v_0,v_3-v_0).
]
Determinante nulo identifica célula degenerada. O sinal do determinante seleciona a orientação geométrica positiva da célula no espaço ambiente.

Para cada face, removemos sucessivamente um vértice da lista ordenada do tetraedro e aplicamos o sinal de bordo ((-1)^i). A paridade da ordem da face em relação à ordem canônica dos rótulos permite comparar as orientações induzidas por tetraedros adjacentes.

Uma face interior deve ter incidência dois e orientações induzidas opostas. Uma face de fronteira deve ter incidência um. Incidência maior que dois é inválida.

## Implementação

Criados:
- `scripts/audit_join_ball_global_orientation.py`
- `scripts/tests/test_join_ball_global_orientation.py`

A auditoria registra, separadamente para fonte e alvo:
- tetraedros examinados;
- faces interiores;
- faces de fronteira;
- faces com incidência inválida;
- conflitos de orientação;
- tetraedros degenerados.

Workflow de CI atualizado para incluir os testes.

## Contagem combinatória esperada

Para o join de um caminho com seis vértices e um ciclo triangular há 15 tetraedros. O complexo tem 33 faces triangulares distintas: 27 interiores, cada uma incidente a duas células, e 6 de fronteira, cada uma incidente a uma célula. O teste verifica essas contagens e a ausência de incidências maiores que dois.

## Limites

A coerência de orientação e a incidência correta são condições necessárias, não suficientes, para uma realização geométrica PL embutida. A auditoria não substitui a condição de interseção exata de todos os pares, não demonstra que a união geométrica é uma 3-bola e não prova isotopia ambiente R1.

## CI

CI **Verify oriented tangle transcription**, execução `51072244283`, job `157695541045`: `Ran 172 tests in 10.827s`, `OK`, conclusão `success`.
