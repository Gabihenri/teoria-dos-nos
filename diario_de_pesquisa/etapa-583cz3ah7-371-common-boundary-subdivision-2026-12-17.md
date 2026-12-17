# Etapa 583-CZ.3-AH.7.371 — subdivisão combinatória comum de fronteiras

**Data:** 17/12/2026  
**Branch:** `research/ah7-371-common-boundary-subdivision`.

## Problema

A AH.7.370 exige ciclos de fronteira com o mesmo número de lados. Essa restrição não deve ser contornada truncando ciclos nem pareando arestas sem subdivisão explícita. A próxima etapa constrói uma subdivisão combinatória comum.

## Construção

Se os ciclos selecionados têm comprimentos (n) e (m), escolhe-se
[
N=\operatorname{lcm}(n,m).
]
Cada aresta de A é subdividida uniformemente em (N/n) segmentos; cada aresta de B, em (N/m) segmentos. As caminhadas das faces e todas as componentes de fronteira são atualizadas substituindo cada referência de aresta pela cadeia de subarestas correspondente. Para uma referência com sinal negativo, a cadeia é expandida em ordem inversa e com sinais negativos.

A subdivisão é puramente combinatória: ela estabelece uma parametrização discreta comum, não igualdade de comprimentos métricos ou de arcos geométricos.

## Resultado de referência

Uma fronteira quadrangular e uma triangular admitem (N=\operatorname{lcm}(4,3)=12). Os fatores de subdivisão são 3 e 4. Após a colagem, o resultado é uma cellulação esférica:
[
V=12,quad E=12,quad F=2,quad b=0,quad\chi=2,quad g=0.
]

## Limites

- A subdivisão uniforme é uma escolha combinatória canônica mínima em número total de lados para os comprimentos fornecidos, não uma escolha métrica única.
- A etapa depende do verificador de colagem orientada AH.7.370.
- Não reconstrói diretamente o mapa ribbon quociente ((D,\alpha,\sigma)).
- Não identifica ainda a subdivisão apropriada na geometria de diagramas Carmi–Cohen.

## Arquivos

- `scripts/verify_stage583cz3ah7_371_common_boundary_subdivision.py`
- `scripts/tests/test_stage583cz3ah7_371_common_boundary_subdivision.py`
- `.github/workflows/verify-ah7-371-common-boundary-subdivision.yml`

**CI homologada:** execução GitHub Actions `50187951172` concluída com sucesso; verificador principal aprovado e 7 testes passaram em 0,14 s. A homologação limita-se à subdivisão combinatória declarada; revisão matemática e integração continuam pendentes.
