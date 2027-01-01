# AH.7.782-C15 — interseções e geração pelos Sylow 2

**Data:** 2027-01-01  
**Estado:** verificador criado; CI pendente.

Os três subgrupos de Sylow 2 de S4 são cópias conjugadas de D8.
Cada par distinto tem interseção exatamente V4, e qualquer par
distinto gera S4. No quociente S4/V4≅S3, as imagens são dois
subgrupos de reflexão distintos, que geram S3.

A união dos três Sylow tem 20 elementos e não é subgrupo. Isso
evita uma interpretação incorreta de que as três restrições
poderiam ser coladas apenas pela união dos seus elementos.
O padrão de interseções indica que uma análise local-global
da extensão integral teria de controlar compatibilidades nos
subgrupos V4 compartilhados e os cociclos de colagem.

O verificador enumera os três Sylow, confirma interseções,
geração e imagens no quociente residual. O resultado é finito
e estrutural; não determina a cisão da extensão com núcleo C0.

Verificador: `verificadores/ah7782_c15_sylow2_intersections_generation.py`.
