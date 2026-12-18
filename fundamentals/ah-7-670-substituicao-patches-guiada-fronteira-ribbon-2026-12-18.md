# AH.7.670 — substituição de patches guiada pela fronteira ribbon calculada

**Data:** 18/12/2026  
**Branch:** main

## 1. Objetivo

Integrar a fronteira calculada na AH.7.669 à operação de substituição AH.7.668, eliminando a necessidade de o chamador fornecer a ordem antiga dos attachments.

## 2. Implementação

Criado:
- scripts/replace_disk_crossing_patch.py
- scripts/tests/test_replace_disk_crossing_patch.py

Atualizado:
- scripts/replace_crossing_patch.py
- scripts/tests/test_patch_boundary_cycles.py
- .github/workflows/verify-oriented-tangle-transcription.yml

API:
replace_disk_crossing_patch(
    tangle,
    selected_crossing_ids,
    replacement_crossings,
    replacement_internal_arcs,
    replacement_boundary_halfedges,
)

A função:
1. valida e calcula patch_boundary_report;
2. exige submapa conectado, gênero ribbon zero e exatamente um ciclo de fronteira;
3. obtém a palavra cíclica antiga diretamente do ciclo ribbon;
4. exige que a palavra de fronteira substituta tenha o mesmo número de attachments e labels distintos;
5. constrói automaticamente o mapa antigo→novo por pareamento posicional das duas palavras;
6. chama o verificador global de substituição, passando a palavra antiga como interface computada certificada;
7. valida a incidência e orientação do tangle resultante.

A API geral AH.668 mantém seu comportamento original de exigir a ordem declarada. A nova via só relaxa essa comparação quando recebe explicitamente uma palavra calculada, que é conferida como uma permutação exata do conjunto de attachments reais.

## 3. Testes

Quatro testes novos:
- substituição de um crossing usando a ordem ribbon calculada;
- rejeição prévia de patch anular com duas fronteiras;
- rejeição de quantidade incompatível de attachments;
- rejeição de halfedges substitutos repetidos.

A expectativa de orientação do attachment c na fixture AH.669 também foi corrigida: o arco parte do crossing e, portanto, é outward.

## 4. CI e correção

A execução anterior #66 (50208868715) falhou em um único teste por expectativa incorreta (c foi rotulado como inward, embora o arco saia do crossing). A expectativa foi corrigida.

- Workflow Verify oriented tangle transcription #70
- execução 50209092376
- job 154848853713
- conclusão success
- log: Ran 90 tests in 0.030s e OK.

Assim, a suíte combinada de transcrição, movimentos de Reidemeister, fronteira ribbon e substituição disk-restricted passou com 90 testes.

## 5. Limites matemáticos

O ciclo antigo é derivado automaticamente do mapa de rotação selecionado. A palavra cíclica do patch substituto ainda é fornecida explicitamente pelo chamador (replacement_boundary_halfedges); a etapa pareia as duas palavras, mas ainda não calcula independentemente a fronteira ribbon do patch substituto a partir de seus crossings e arcos internos.

A condição connected + genus zero + um ciclo certifica que o espessamento ribbon abstrato do submapa é um disco. Ela não prova, isoladamente, que esse disco esteja corretamente embutido na região planar do diagrama global, nem que a operação seja uma isotopia ambiente ou um movimento R1/R2/R3. Para isso, precisamos verificar a compatibilidade dos sistemas de rotação local e global, a posição dos attachments e a ausência de intrusões do exterior.

**Classificação:** substituição combinatória guiada pela fronteira ribbon do patch antigo, com validação global do tangle; realização planar e equivalência de Reidemeister permanecem abertas. G2 não é homologada por esta etapa.
