# AH.7.671 — fronteiras ribbon independentes e correspondência cíclica ancorada

**Data:** 18/12/2026  
**Branch:** main

## Objetivo

Eliminar a lista ordenada de attachments do patch substituto. Calcular a fronteira ribbon tanto do patch original quanto do patch novo e construir o pareamento a partir das duas palavras cíclicas.

## Implementação

Novo recurso em `scripts/patch_boundary_cycles.py`:

`patch_boundary_report_from_patch(crossings, internal_arcs)`

A função recebe somente os crossings e os arcos internos do patch substituto. Cada halfedge não emparelhado por arco interno é tratado como attachment formal. Não exige tangle ambiente de quatro portos, portanto admite qualquer número de attachments. Verifica IDs, rotações locais, pares over opostos, sinais, endpoints dos arcos internos, uso único de halfedges, componentes, ciclos de fronteira e gênero ribbon.

A API `replace_disk_crossing_patch` agora calcula independentemente:
- a fronteira do patch antigo por `patch_boundary_report`;
- a fronteira do patch substituto por `patch_boundary_report_from_patch`.

Ambos devem ser vizinhanças disco ribbon: conectadas, gênero zero e com exatamente um ciclo de fronteira. Os números de attachments devem coincidir.

## Ambiguidade de fase e âncora

Duas palavras cíclicas não baseadas determinam uma ordem cíclica, mas não uma bijeção pontual única: há tantas correspondências quanto rotações possíveis. Escolher a menor label lexicalmente seria uma convenção nominal, não um dado geométrico.

Por isso, a nova API exige uma única correspondência-âncora:

`attachment_anchor=(halfedge_antigo, halfedge_novo)`

A âncora fixa a fase. Cada ciclo é rotacionado até começar na sua âncora e os labels são pareados posição a posição. Assim, o restante da correspondência é determinado pela ordem cíclica positiva induzida pelos mapas ribbon. Não se exige nem se aceita uma lista ordenada completa do chamador.

## Testes

Seis testes específicos cobrem:
- cálculo independente da fronteira de substituição;
- substituição válida com âncora;
- rejeição de patch original anular;
- rejeição de patch substituto anular;
- rejeição de números diferentes de attachments;
- rejeição de âncora fora dos ciclos e de halfedge reutilizado em arcos internos.

## CI

Workflow **Verify oriented tangle transcription #77**, execução `50209592884`, job `154850526926`:
- conclusão: `success`;
- log: `Ran 92 tests in 0.027s`, `OK`.

As duas tentativas anteriores falharam por um erro de construção de tupla nos diagnósticos dos patches não-disco; a suíte identificou o problema e a correção foi validada na execução #77.

## Limites matemáticos

O cálculo é independente dos dados de interface ordenada, mas a âncora continua necessária para determinar a correspondência ponto a ponto. A correspondência preserva a ordem cíclica ribbon escolhida, não prova que os dois patches estejam geometricamente embutidos no mesmo disco plano.

O verificador não certifica isotopia ambiente, ausência de intrusão do exterior, equivalência por Reidemeister, nem que a substituição seja R1/R2/R3. A orientação e os sinais são dados combinatórios do modelo; a realização geométrica continua sendo uma etapa distinta.

**Classificação:** certificado combinatório de duas fronteiras ribbon disco e correspondência cíclica ancorada, com validação global do tangle após o splice. Embedding planar global e isotopia permanecem abertos. G2 continua não homologada.
