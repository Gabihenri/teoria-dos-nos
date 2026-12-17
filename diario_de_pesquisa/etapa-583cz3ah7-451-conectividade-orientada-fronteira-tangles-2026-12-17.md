# Etapa 583-CZ.3-AH.7.451 — conectividade orientada na fronteira de tangles

**Data:** 17/12/2026  
**Frente:** reconstrução independente de G2 e auditoria dos movimentos locais de Reidemeister  
**Branch:** `main`

## Motivação

O verificador anterior `verify_oriented_tangle_transcription.py` validava a ordem cíclica local, a incidência dos semiarcos, o ramo superior, o sinal declarado e a orientação de entrada/saída em cada strand. A comparação de fronteira, porém, registrava apenas a orientação de cada porto. Isso é necessário, mas não registra explicitamente qual porto de entrada está conectado a qual porto de saída ao percorrer as strands.

Para uma auditoria relativa à fronteira, convém distinguir:
1. assinatura de orientação dos portos;
2. pareamento efetivo dos portos induzido pela continuação das strands nos crossings;
3. equivalência por isotopia relativa à fronteira.

A terceira propriedade não decorre das duas primeiras, mas a segunda é uma condição combinatória adicional que pode ser verificada.

## Resultado implementado

Foi acrescentada a função `boundary_connectivity_signature(tangle)` em `scripts/verify_oriented_tangle_transcription.py`.

O algoritmo:
- constrói, em cada crossing, a continuação de cada semiarco pelo semiarco diametralmente oposto;
- inicia o percurso em cada porto orientado para dentro do disco;
- segue os arcos orientados e atravessa os crossings pela mesma strand;
- registra o porto de saída alcançado;
- detecta ciclos ou continuações ausentes.

A função retorna uma assinatura ordenada de pares (porto inicial, porto final). A comparação `relative_boundary_errors` agora rejeita tangles cuja assinatura de conectividade difira, mesmo quando a orientação individual de todos os portos coincide.

## Teste discriminante

O caso sintético de referência possui:
- assinatura de orientação: N e W outgoing; E e S incoming;
- conectividade: N→S e W→E.

Foi construído um segundo tangle sintético com a mesma assinatura de orientação, mas com a continuação local alterada:
- conectividade: N→E e W→S.

O novo teste exige que:
1. as assinaturas de orientação sejam iguais;
2. as assinaturas de conectividade sejam diferentes;
3. a comparação relativa à fronteira rejeite o par.

Esse é um teste discriminante: demonstra que a verificação anterior não confundia orientação de portos com conectividade de strands.

## Limites matemáticos

- A assinatura é calculada a partir de uma transcrição combinatória fornecida; não extrai dados de imagens.
- A continuação nos crossings usa a estrutura de strands indicada pela ordem cíclica e pelos semiarcos opostos.
- Igualdade das assinaturas não prova isotopia planar nem fornece uma sequência de movimentos Reidemeister.
- Uma transcrição correta da figura original, incluindo embedding planar, over/under, sinais e orientação, continua indispensável.
- Portanto, esta etapa melhora a condição necessária de equivalência relativa à fronteira, mas **não homologa G2, G4, G5, G6 ou G7**.

## Arquivos alterados

- `scripts/verify_oriented_tangle_transcription.py`
- `scripts/tests/test_oriented_tangle_transcription.py`

## CI

Execução inicial `50168461109`: falhou por erro de chave na implementação da travessia. O log foi inspecionado e a função corrigida para indexar a continuação pelo rótulo global do semiarco.  
Execução corrigida `50168573766`: **success**, job `154710236498`. Os 14 testes iniciais passaram, incluindo os dois novos testes discriminantes de conectividade e preservação do pareamento na fronteira. Em seguida, foi acrescentado um caso sintético com dois crossings para verificar a travessia em cadeia; a CI `50168680709` concluiu com **success**, job `154710599181`, totalizando 15 testes aprovados.  
A aprovação homologa o verificador sobre os tangles sintéticos; não homologa a transcrição das figuras de Carmi–Cohen.

## Próximo passo

Com o caso sintético de dois crossings aprovado, preencher a transcrição real de G2 para L=3 diretamente das figuras das pp. 45–46 do PDF v1. O teste de conectividade em cadeia não deve ser confundido com a transcrição da fonte primária.
