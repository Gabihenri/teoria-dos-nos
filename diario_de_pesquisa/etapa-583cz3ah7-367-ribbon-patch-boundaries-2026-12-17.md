# Etapa 583-CZ.3-AH.7.367 — patches ribbon e ciclos genuínos de fronteira

**Data:** 17/12/2026  
**Branch:** `main`.

## Objetivo
Representar diretamente uma superfície ribbon com fronteira por seu grafo ribbon: conjunto finito de darts (D), involução sem pontos fixos (alpha) que emparelha as extremidades das bandas e permutação (sigma) cujos ciclos são as rotações locais nos discos de vértice.

## Convenção combinatória
Define-se
[
arphi=sigmacircalpha.
]
Na convenção adotada, cada ciclo de (arphi) percorre uma componente da fronteira da superfície espessada. Diferentemente de uma superfície fechada obtida por preenchimento de faces, aqui esses ciclos são a fronteira real do patch ribbon.

Para um grafo ribbon conexo e orientável:
[
chi=V-E,qquad chi=2-2g-b,
]
em que (b=c(arphi)). Portanto:
[
g=rac{2-b-(V-E)}2.
]
A implementação exige que o numerador seja não negativo e par.

## Casos de referência
**Disco:** um grafo com dois vértices e uma banda-ponte:
[
V=2, E=1, b=1, chi=1, g=0.
]
**Anel:** um vértice com uma banda de laço não torcida e extremidades alternadas:
[
V=1, E=1, b=2, chi=0, g=0.
]
Os ciclos de (arphi) são, respectivamente, um ciclo de comprimento 2 e dois ciclos de comprimento 1.

## Validações
O verificador checa cobertura disjunta dos darts pelos ciclos de vértices, emparelhamento de arestas, involução (alpha), ciclos de (arphi), conectividade e consistência de Euler para superfície orientável conexa. Os testes incluem disco, anel, conectividade e entradas inválidas.

## Limitações
- O modelo considera bandas não torcidas e superfícies orientáveis.
- Não implementa ainda a colagem de duas componentes de fronteira.
- A contagem de ciclos é válida para a convenção de permutação declarada; não se deve misturar com convenções alternativas de (arphi).
- Não reconstrói diagramas de nós nem calcula invariantes de nós.
- O verificador certifica as propriedades combinatórias dos exemplos e a consistência da fórmula, não um teorema novo sobre todas as superfícies.

## Arquivos
- `scripts/verify_stage583cz3ah7_367_ribbon_patch_boundaries.py`
- `scripts/tests/test_stage583cz3ah7_367_ribbon_patch_boundaries.py`
- `.github/workflows/verify-stage583cz3ah7-367.yml`

## Auditoria da CI
A primeira execução confirmou o verificador, mas um teste negativo usava um dart inexistente, acionando validação anterior à sobreposição pretendida. O fixture foi corrigido para usar quatro darts válidos em dois pares de arestas, com ciclos de vértice sobrepostos. A execução corrigida `50046583779` concluiu com sucesso: 7 testes passaram em 0,09 s.

**Estado:** homologada para o escopo declarado.
