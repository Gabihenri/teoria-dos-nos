# Etapa 583-CZ.3-AH.7.362 — colagem por ciclos genuínos de fronteira

**Data:** 17/12/2026  
**Branch:** `main`.

## Objetivo
Substituir o emparelhamento informal de darts por uma representação explícita de ciclos de fronteira em uma cellulação de superfícies.

## Modelo
Cada superfície é descrita por:
- conjunto finito de vértices;
- conjunto finito de arestas;
- número de 2-células;
- lista de ciclos de fronteira, cada qual uma sequência orientada de arestas com endpoints compatíveis.

A colagem escolhe um ciclo de cada superfície e fornece uma bijeção de arestas. A identificação deve inverter a orientação: início de uma aresta de A identifica-se ao fim da aresta correspondente de B, e vice-versa. A consistência dos vértices identificados é verificada.

Se cada ciclo tem (n) arestas, a colagem identifica (n) pares de arestas e (n) pares de vértices. Logo:
[
V=V_1+V_2-n,quad E=E_1+E_2-n,quad F=F_1+F_2,
]
e portanto
[
chi=V-E+F=chi_1+chi_2.
]
A fronteira perde exatamente as duas componentes coladas:
[
b=b_1+b_2-2.
]
Para superfícies orientáveis conexas, isso implica (g=g_1+g_2).

## Exemplo explícito
Dois discos quadrangulados, cada um com (V=4,E=4,F=1), são colados ao longo de seus ciclos quadrangulares com orientação invertida. O quociente tem (V=4,E=4,F=2), (chi=2), nenhuma fronteira e gênero zero: uma esfera.

## Testes
- validação de fechamento e consistência dos ciclos;
- rejeição de emparelhamento incompleto;
- rejeição de identificação que não inverte orientação;
- exemplo disco + disco;
- 144 combinações de parâmetros topológicos para conferir (g=g_1+g_2).

## Limite atual
Este é um procedimento de colagem em nível de cellulação com ciclos de fronteira explícitos. Ainda não reconstrói a rotação cíclica completa de um mapa ribbon nem suas permutações (alpha,sigma,arphi). Essa ponte será uma etapa separada; não se deve chamar o presente algoritmo de reconhecedor geral de diagramas de nós.

## Arquivos
- `scripts/verify_stage583cz3ah7_362_boundary_cycle_cellulation.py`
- `scripts/tests/test_stage583cz3ah7_362_boundary_cycle_cellulation.py`
- `.github/workflows/verify-stage583cz3ah7-362.yml`

**Estado inicial:** CI pendente.
