# AH.7.682 — levantamento espacial exato do crossing de um patch R1

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

A AH.7.663 fornece um diagrama planar racional com um único crossing próprio. Esta etapa acrescenta alturas racionais aos vértices do patch para resolver o crossing projetado em três dimensões, sem confundir a representação diagramática com uma prova de isotopia.

## Construção

Usamos exatamente o patch planar da AH.7.663. A poligonal posterior tem vértices
[
A, (0,2), (2,0), (0,0), (2,2), B.
]
O crossing projetado é (Q=(1,1)), entre os segmentos de índices 1 e 3. Atribuímos alturas
[
(0,1,1,0,0,0)
]
aos seis vértices. Assim, no ponto projetado (Q), a ramificação declarada over tem altura (1), enquanto a ramificação under tem altura (0). A separação vertical é estrita e exata.

## Implementação

Criados:
- `scripts/verify_r1_spatial_lift.py`
- `scripts/tests/test_r1_spatial_lift.py`

A API `audit_r1_spatial_lift`:
1. revalida o certificado planar R1 da AH.663;
2. exige um número de alturas igual ao número de vértices de cada caminho;
3. localiza exatamente o crossing projetado;
4. interpola as alturas com aritmética racional;
5. exige que a ramificação over esteja estritamente acima da under.

Testes cobrem levantamento válido, alturas iguais e ordem over/under invertida. Workflow atualizado para push e pull request.

## Limites

O certificado resolve a ambiguidade over/under no crossing projetado. **Não certifica que a poligonal espacial completa é um embedding**, pois não testa todos os pares de segmentos não adjacentes em 3D. Também não constrói uma isotopia ambiente entre os patches espaciais antes/depois, nem prova que a projeção corresponde a uma família contínua de isotopias. Portanto, não é uma homologação PL de R1.

## Classificação

Levantamento espacial racional local do crossing de R1, com separação vertical estrita. Evidência geométrica exata e limitada ao crossing; isotopia ambiente e embedding global permanecem questões abertas.

## CI

CI **Verify oriented tangle transcription #95**, execução `51065021243`, job `157670755973`: `Ran 133 tests in 0.032s`, `OK`, conclusão `success`.
