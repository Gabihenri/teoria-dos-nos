# Etapa 583-CZ.3-AH.7.376 — refinamento comum de fronteiras CW

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Problema

AH.7.374 exige que as componentes de fronteira coladas tenham o mesmo número de arestas. AH.7.375 integrou o espessamento ribbon à colagem, mas herdou essa restrição. Esta etapa remove a exigência de subdivisões inicialmente iguais, sem alterar o espaço topológico representado.

## Construção

Se uma componente tem (m) arestas e a outra tem (n), escolhemos:
[
N=\operatorname{lcm}(m,n).
]
Cada aresta da primeira componente é subdividida em (N/m) segmentos; cada aresta da segunda, em (N/n) segmentos. As duas fronteiras passam a ter exatamente (N) arestas.

Para cada aresta orientada (e=(u,v)), a subdivisão introduz uma cadeia:
[
u=w_0\to w_1\to\cdots\to w_{q-1}\to w_q=v.
]
Toda ocorrência positiva de (e) numa palavra de incidência é substituída pela cadeia na ordem direta; toda ocorrência negativa é substituída pela cadeia inversa, com sinais negativos.

A operação é uma subdivisão celular: acrescenta (q-1) vértices e (q-1) arestas, sem alterar as 2-células. Portanto:
[
\Delta\chi=(q-1)-(q-1)=0.
]

Após refinar cada par, a rotina delega a colagem ao mecanismo já testado de AH.7.374. Os deslocamentos cíclicos são interpretados na fronteira refinada.

## Implementação

- `scripts/verify_stage583cz3ah7_376_common_boundary_refinement.py`
- `scripts/tests/test_stage583cz3ah7_376_common_boundary_refinement.py`
- `.github/workflows/verify-stage583cz3ah7-376.yml`

Funções principais:
- `subdivide_boundary_component`: subdivide uma componente, reescrevendo todas as palavras de faces.
- `refine_paired_boundaries`: escolhe o mínimo múltiplo comum para cada par.
- `compose_cw_with_common_refinement`: refina e executa o quociente.
- `compose_ribbon_with_common_refinement`: integra diretamente a saída de AH.7.375.

## Exemplos e previsões verificáveis

- Triângulo e quadrado: (N=\operatorname{lcm}(3,4)=12).
- Polígonos de 5 e 7 arestas: (N=35).
- Dois discos poligonais após refinamento 3/4: o quociente tem 12 vértices, 12 arestas e 2 faces, logo (chi=2).
- A subdivisão isolada preserva (chi) em cada entrada; a colagem pelo círculo preserva a soma das características.

## Testes planejados

A suíte cobre:
1. refinamento 3/4 e colagem;
2. preservação de Euler;
3. reescrita reversa de incidências negativas;
4. fronteiras 5/7;
5. rejeição de alvos que não sejam múltiplos;
6. índices inválidos;
7. pares repetidos;
8. preservação de arestas internas;
9. ausência de mutação dos dados de entrada.

## Estado epistemológico e limites

**Demonstrado:** subdividir uma aresta em uma cadeia é uma subdivisão celular que preserva o espaço e a característica de Euler. O mínimo múltiplo comum fornece uma subdivisão combinatória comum para dois ciclos finitos.

**A verificar computacionalmente:** correção da reescrita de todas as palavras de incidência e da integração com AH.7.374 nos casos cobertos pela suíte.

**Limites:** a rotina pressupõe componentes de fronteira circulares, arestas com extremos explicitamente registrados e ciclos simpliciais sem repetição de vértices/arestas. Não resolve ainda mapas de fronteira não injetivos, quocientes singulares anteriores ao refinamento, ou colagens com ramificações. A classificação de orientabilidade e gênero permanece fora do escopo.

## Critério de homologação

A etapa só será considerada homologada depois que o verificador e todos os testes da CI AH.7.376 passarem. A aprovação computacional valida os casos implementados, não substitui a demonstração matemática geral.


## Homologação computacional

- [Execução 50050452209](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50050452209) — sucesso.
- [Execução 50050487861](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50050487861) — sucesso, incluindo o diário atualizado.
- Verificador principal aprovado e nove testes aprovados.
- A suíte confirma os refinamentos 3/4 → 12 e 5/7 → 35, a preservação de Euler, a reescrita de incidências negativas, a preservação de arestas internas e a ausência de mutação das entradas.

**Homologação limitada:** ciclos simpliciais finitos com extremos explícitos e subdivisão uniforme de cada aresta de uma componente. O mínimo múltiplo comum é matematicamente mínimo entre subdivisões uniformes por aresta, não necessariamente entre todos os refinamentos celulares possíveis.
