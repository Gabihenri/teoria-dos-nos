# AH.7.717 — cartas projetivas sobre triplas sobrepostas de segmentos R1

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

As AH.715–AH.716 certificaram projeções comuns em pares de segmentos adjacentes. Esta etapa fortalece a cobertura local: cada carta deve ser válida em três segmentos consecutivos, de modo que cartas vizinhas se sobreponham em dois segmentos.

## Dados e certificado racional

Para os cinco vetores orientados
[
egin{aligned}
d_1&=(1/2,1/2,1),&
d_2&=(2,-2,0),&
d_3&=(-2,0,-1),\
d_4&=(2,2,-1),&
d_5&=(1/2,-1,3),
end{aligned}
]
escolhem-se três direções:

| Janela | Direção (w) | Produtos escalares nos três segmentos |
|---|---|---|
| (d_1,d_2,d_3) | ((-9/4,-11/4,7/2)) | (1,1,1) |
| (d_2,d_3,d_4) | ((0,-1/2,-2)) | (1,2,1) |
| (d_3,d_4,d_5) | ((-8,16,9)) | (7,7,7) |

Todos os produtos são estritamente positivos. As três janelas cobrem os cinco segmentos e se sobrepõem consecutivamente.

## Resultado

Cada janela de três segmentos consecutivos é um gráfico PL estritamente crescente sobre uma direção linear racional. Cartas vizinhas compartilham dois segmentos completos, e não apenas um vértice.

Isso fornece uma cobertura projetiva local com sobreposição de comprimento positivo ao longo do arco.

## Implementação

Criados:
- `scripts/audit_three_segment_projection_charts.py`
- `scripts/tests/test_three_segment_projection_charts.py`

O auditor verifica coordenadas racionais, ordenação e cobertura das janelas, direções não nulas e positividade estrita dos produtos escalares. Três testes cobrem o certificado, direção inválida e janela ausente. Workflow atualizado.

## Limites

A sobreposição das cartas é uma propriedade da projeção unidimensional do arco. Não fornece, por si só, cartas tridimensionais compatíveis, espessamentos disjuntos, uma triangulação geométrica embutida, nem controle da fronteira de uma bola comum. Também não constrói isotopia ambiente. A AH.707 continua reaberta e G2 não homologada.

## CI

CI Verify oriented tangle transcription, execução 51082095047, job 157729620326: Ran 211 tests in 53.830s, OK, conclusão success.
