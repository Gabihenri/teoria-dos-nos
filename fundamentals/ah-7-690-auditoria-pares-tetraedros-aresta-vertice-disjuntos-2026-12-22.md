# AH.7.690 — auditoria de pares de tetraedros que compartilham aresta, vértice ou nenhum vértice

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Complementar AH.689. A etapa anterior tratava pares que compartilham uma face triangular. Aqui implementamos critérios exatos e conservadores para pares com interseção combinatória prevista de dimensão 1, 0 ou -1: aresta, vértice ou nenhum vértice comum.

## Critérios

### Aresta comum

Procuramos um plano estritamente separador que contenha a reta da aresta comum. Se os dois vértices restantes de um tetraedro ficam estritamente de um lado e os dois vértices restantes do outro tetraedro ficam estritamente do lado oposto, a interseção dos tetraedros é exatamente a aresta comum.

### Vértice comum

Procuramos um plano estritamente separador que passe pelo vértice comum. Se os três vértices restantes de cada tetraedro ficam em semiespaços abertos opostos, a interseção é exatamente o vértice comum.

### Nenhum vértice comum

Aplicamos o teorema do eixo separador (SAT) para poliedros convexos em três dimensões. Os eixos candidatos são:
- normais às faces triangulares de cada tetraedro;
- produtos vetoriais entre direções de arestas dos dois tetraedros.

Se houver separação estrita em algum eixo, os tetraedros são disjuntos.

Todos os cálculos usam coordenadas racionais e sinais exatos.

## Implementação

Criados:
- `scripts/audit_join_tetrahedron_lower_dimensional_pairs.py`
- `scripts/tests/test_join_tetrahedron_lower_dimensional_pairs.py`

O auditor trata pares de tetraedros e registra certificados de aresta, vértice e disjunção. Pares sem separador estrito são inconclusivos e não recebem aprovação.

Quatro testes cobrem:
1. separação estrita por aresta comum;
2. separação estrita por vértice comum;
3. tetraedros disjuntos certificados pelo SAT;
4. caso sem certificado estrito, corretamente inconclusivo.

O workflow de CI foi atualizado para executar esses testes.

## Limite matemático

Os critérios são suficientes, não necessários: um par pode ter a interseção correta e ainda assim não ser certificado por esses separadores estritos. Além disso, a etapa ainda não fornece uma certificação global completa para a lista concreta de tetraedros do join geométrico da AH.687: os pares inconclusivos precisam ser resolvidos ou a realização geométrica precisa ser redesenhada.

A AH.690 não prova que a união é uma 3-bola embutida, não prova isotopia ambiente R1 e não homologa G2.

## CI

CI **Verify oriented tangle transcription**, execução `51068002657`, job `157681000085`: `Ran 153 tests in 0.040s`, `OK`, conclusão `success`. A primeira execução revelou duas falhas nos casos de separação; os candidatos de normal foram ampliados e a execução subsequente passou.
