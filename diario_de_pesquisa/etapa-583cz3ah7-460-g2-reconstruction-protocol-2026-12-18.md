# Etapa 583-CZ.3-AH.7.460 — protocolo canônico de reconstrução independente de G2, L=3

**Data:** 18/12/2026  
**Branch:** research/ah7-460-g2-reconstruction-protocol  
**Base:** main em f41ed6db5c4a1ad3dd315d4bfb01298cd037fcc7.

## Objetivo
Transformar os requisitos da AH.7.459 em protocolo verificável, sem preencher lacunas com a transcrição externa de Barnett.

## Formato canônico
Especificamos registros para crossings, portos, arestas, endpoints, correspondências entre painéis e certificados locais de movimentos de Reidemeister. A ordem cíclica de cada crossing é anti-horária. Os pares de ramos opostos são determinados por essa ordem; over e under devem ser pares opostos complementares. Cada campo mantém estado de evidência e confiança. Dados não legíveis permanecem nulos.

## Não circularidade
O template proíbe usar o ledger externo para preencher dados ausentes. A comparação só é permitida depois de congelar a transcrição independente. A comparação de rotações admite rotação cíclica; reflexão exige declaração explícita de reversão da orientação do plano.

## Verificador e testes
O verificador checa unicidade de IDs/portos, quatro portos distintos por crossing, pares over/under opostos e complementares, não reutilização de portos por arestas, referências a portos/endpoints declarados e proibição de contaminação pelo ledger externo. Testes adversariais cobrem duplicação, par over inválido, pares não complementares, porto usado duas vezes, contaminação externa e congelamento inconsistente.

## Resultado e limite
**Concluído:** protocolo e formato de coleta reproduzível, com template vazio. **Não concluído:** reconstrução da figura; não há crossing IDs, portos ou arestas atribuídos à figura original. O verificador não prova planaridade, isotopia ambiente nem isotopia relativa à fronteira. A etapa não resolve a objeção de Barnett.

## Artefatos
- docs/g2-independent-reconstruction-protocol.md
- data/g2_reconstruction_template_L3.json
- scripts/verify_g2_reconstruction_template_AH7_460.py
- scripts/tests/test_g2_reconstruction_template_AH7_460.py
- workflow dedicado e este diário.
