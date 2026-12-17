# Etapa 583-CZ.3-AH.7.365 — quociente explícito de cellulações na fronteira

**Data:** 17/12/2026  
**Branch:** `main`.

## Objetivo
Avançar da correspondência abstrata de ciclos (AH.7.364) para uma identificação efetiva de uma cellulação bidimensional ao longo de duas componentes de fronteira. O objeto construído é um quociente CW descrito por vértices, arestas, faces e ciclos orientados de fronteira.

## Dados e operação
Cada aresta possui dois extremos. Faces e fronteiras são caminhadas orientadas, registradas por pares (identificador_da_aresta, sinal). A colagem escolhe dois ciclos declarados de fronteira, exige o mesmo número de arestas e identifica, em orientação reversa, os extremos correspondentes:
[
s_A(e_i)\sim t_B(f_{k-i}),\qquad
t_A(e_i)\sim s_B(f_{k-i}).
]
As arestas pareadas passam a uma única aresta quociente; nas incidências da segunda cellulação, o sinal da aresta identificada é invertido relativamente à orientação representativa da primeira. As faces permanecem distintas; os ciclos não selecionados permanecem como fronteiras.

## Exemplo
Duas cópias de um disco quadrangular são coladas pelas fronteiras:
[
V=4,quad E=4,quad F=2,quad b=0,quad \chi=V-E+F=2.
]
A cellulação quociente tem a característica de Euler da esfera.

## Limitações e auditoria
- O código valida fechamentos de caminhadas, incidências e correspondência completa.
- A operação é um quociente de cellulações, não uma reconstrução de (alpha,sigma) de um mapa ribbon.
- A implementação mínima exige identificadores disjuntos entre patches e rejeita arestas que se tornem laços no quociente; uma versão geral deverá permitir loops e arestas paralelas.
- A etapa não reconhece diagramas de nós nem calcula invariantes.
- A colagem é orientada: a identificação dos extremos usa sentidos opostos nas duas fronteiras.

A reconstrução do sistema de rotações a partir da cellulação quociente permanece como problema posterior; não se declara resolvido por este resultado.

## Arquivos
- `scripts/verify_stage583cz3ah7_365_cellulation_quotient.py`
- `scripts/tests/test_stage583cz3ah7_365_cellulation_quotient.py`
- `.github/workflows/verify-stage583cz3ah7-365.yml`

**Auditoria de CI:** a primeira execução encontrou uma expectativa incorreta no teste de subdivisão desigual: o fixture usado não era um ciclo de fronteira declarado. O fixture foi corrigido para comparar uma fronteira quadrangular válida com uma triangular válida. Também foi acrescentado teste explícito da inversão dos sinais das arestas da segunda face após a identificação. Nova execução necessária para homologação.
