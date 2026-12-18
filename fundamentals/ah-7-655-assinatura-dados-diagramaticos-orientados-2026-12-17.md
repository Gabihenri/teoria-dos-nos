# AH.7.655 — assinatura dos dados diagramáticos orientados

**Data:** 17/12/2026  
**Branch:** `main`

## Objetivo

Fortalecer a comparação combinatória entre transcrições de tangles sem confundir igualdade dos dados codificados com equivalência por isotopia ou movimentos de Reidemeister.

## Implementação

Foram acrescentadas duas funções em `scripts/verify_oriented_tangle_transcription.py`:

- `diagram_data_signature(tangle)`: produz uma assinatura determinística dos dados fornecidos;
- `diagram_data_errors(initial, final)`: compara as assinaturas e identifica divergências.

A assinatura inclui:
1. ordem cíclica marcada dos portos;
2. para cada crossing, seu identificador, rotação cíclica local, par over e sinal;
3. incidência orientada dos arcos (origem e destino).

Ela ignora somente:
- os identificadores nominais dos arcos;
- o ponto inicial escolhido para escrever uma rotação cíclica.

A normalização local considera as quatro rotações cíclicas do mesmo ciclo e escolhe a representação lexicograficamente mínima. **Não identifica a rotação com sua inversa**, pois a reflexão altera a orientação do sistema de rotação. Identificadores de crossings e halfedges permanecem fixos; portanto, isto ainda não é um algoritmo geral de isomorfismo de mapas combinatórios.

## Testes discriminantes

Foram adicionados três testes:

- renomear os arcos e deslocar ciclicamente o início da rotação não altera a assinatura;
- mudar o par over/under é detectado mesmo quando a conectividade das strands permanece igual;
- inverter a rotação local não é confundido com uma simples rotação cíclica.

Os testes anteriores continuam cobrindo incidência, orientação, conectividade da fronteira e componentes fechadas.

## Interpretação matemática

A nova assinatura é mais forte que as assinaturas de fronteira usadas isoladamente: ela compara os dados diagramáticos completos dentro da convenção de rótulos fixos. Ela pode certificar igualdade desses dados após as duas normalizações declaradas.

Entretanto, há três níveis distintos:

1. **Igualdade da assinatura:** os dados codificados coincidem sob as normalizações implementadas.
2. **Isomorfismo de mapas/tangles:** exige permitir renomeações coerentes de crossings e halfedges, preservando incidência, rotação, fronteira e estrutura over/under.
3. **Equivalência topológica:** exige demonstrar uma isotopia relativa à fronteira ou uma sequência válida de movimentos de Reidemeister, respeitando as condições do problema.

A implementação desta etapa alcança apenas o primeiro nível. Ela não decide os níveis 2 ou 3, nem certifica por si só a admissibilidade de uma configuração como movimento R3.

## CI e estado

A alteração disparou os workflows de transcrição orientada e de planarity:
- transcrição orientada #27, execução `50205050429`, job `154835373338`: **success**, 20 testes aprovados, incluindo os três novos testes;
- planarity #10, execução `50205040674`, job `154835339254`: **success**, 5 testes aprovados.

A execução #26 (`50205040670`) também passou, mas foi disparada antes da inclusão dos três novos testes; a homologação da alteração completa é a execução #27. G2 continua sem homologação geométrica independente.
