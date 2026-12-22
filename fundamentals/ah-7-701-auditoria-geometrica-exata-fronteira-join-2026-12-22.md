# AH.7.701 — auditoria geométrica exata da fronteira do join

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Passar da esfera combinatória da AH.700 para uma verificação da realização geométrica concreta das seis faces triangulares da fronteira, usando coordenadas racionais.

## Método

Para cada triângulo de fronteira:
1. Calculamos o produto vetorial de dois lados; vetor nulo significa degenerescência.
2. Para cada par de triângulos, formulamos a interseção por pesos baricêntricos não negativos, com soma um em cada triângulo e igualdade das três coordenadas.
3. Enumeramos bases racionais do sistema linear de cinco equações e seis variáveis para recuperar os pontos extremos da interseção.
4. Se os triângulos não compartilham vértices combinatórios, a interseção deve ser vazia.
5. Se compartilham vértices, todos os pontos extremos da interseção devem pertencer ao simplex gerado pelos vértices compartilhados.

Como cada interseção é convexa, o controle de seus pontos extremos é suficiente para verificar a igualdade com o simplex compartilhado.

## Implementação

Criados:
- `scripts/audit_join_ball_boundary_geometry.py`
- `scripts/tests/test_join_ball_boundary_geometry.py`

O verificador usa os pontos racionais dos dois extremos do caminho e os três vértices do ciclo para construir as seis faces da fronteira. Registra triângulos degenerados e pares com interseção incompatível.

Workflow de CI atualizado.

## Limites

A auditoria cobre a superfície de fronteira triangular. Mesmo que a fronteira seja geometricamente embutida, isso não prova que o preenchimento pelos 15 tetraedros seja embutido: ainda é necessário verificar as interseções globais de todas as células e a compatibilidade entre fronteira e interior. Tampouco prova a isotopia ambiente R1. A certificação depende das coordenadas racionais fornecidas; não cria automaticamente uma extensão geométrica do mapa abstrato.

## CI

CI **Verify oriented tangle transcription**, execução `51073364567`, job `157699386828`: `Ran 176 tests in 9.147s`, `OK`, conclusão `success`. A execução anterior falhou por uma fixture de degenerescência que não compartilhava o vértice de fronteira esperado; a fixture foi corrigida e a execução seguinte passou.
