# Etapa 583-CZ.3-AH.7.470 — certificado de consistência entre camadas — 18/12/2026

**Branch:** `research/ah7-470-cross-layer-planarity-certificate`  
**Base:** AH.7.469, branch `research/ah7-469-closed-diagram-reconstruction`.

## Motivação e literatura
Um Gauss word não é automaticamente realizável por uma curva plana. Jeff Erickson apresenta teste para códigos assinados via contagem de faces e condições de Euler; o problema para códigos não assinados é distinto. Rosenstiehl e formulações posteriores fornecem critérios de realizabilidade por grafos de interlaçamento. Fontes de consulta: Erickson, *Computational Topology* — notas 07-Gauss-codes (https://jeffe.cs.illinois.edu/teaching/comptop/2023/notes/07-Gauss-codes.html); artigo sobre realizabilidade de Gauss diagrams (https://livrepository.liverpool.ac.uk/3187266/1/Gauss_realizability_July_2023%20%281%29.pdf); definição de rotação e mapa combinatório (https://jeffe.cs.illinois.edu/teaching/comptop/2023/notes/09-planar-graphs.html).

## Construção
O certificado integra AH.7.468 e AH.7.469 ao mapa de rotação AH.7.462. Os vértices são crossings; a rotação local é a ordem cíclica dos quatro darts; cada arco dirigido corresponde a uma aresta não orientada do mapa. As caminhadas faciais são calculadas por phi=sigma o alpha e o gênero por Euler. Exige genus zero e consistência de decoração/fluxo.

## Fixture e testes
Fixture sintética com dois cruzamentos, duas componentes fechadas e mapa planar conectado. Seis testes cobrem aceitação, rotação refletida, endpoint ausente, sinal incoerente, aresta duplicada e alteração não planar/incompatível.

## Limites
O certificado prova planaridade do mapa combinatório e consistência interna dos dados fornecidos, não correção de transcrição visual. Não é teste completo de equivalência entre Gauss paragraphs nem certifica isotopia/Reidemeister. Não gera PD-code canônico: a ordem de entradas depende de convenções locais que precisam ser auditadas. Não usa paridade simples como condição suficiente. Nenhuma fixture deriva de G2.
