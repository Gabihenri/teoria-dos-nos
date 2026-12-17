# Etapa 583-CZ.3-AH.7.501 — codificação reversível por simetria de reversão

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`

## Hipótese
As oito classes AH.494 formam seis órbitas sob a reversão: quatro classes fixas e dois pares. Nas classes fixas, os histogramas são simétricos por transposição. Isso sugere guardar apenas o triângulo superior nas classes fixas e um representante completo em cada par.

## Teste
O verificador reconstrói o censo AH.494, codifica as seis órbitas, decodifica-as e exige igualdade exata com os oito histogramas originais. Mede JSON compacto e gzip determinístico, contabilizando metadados, assinaturas, modos e cardinalidades.

## Critério de conclusão
Somente declarar economia se o número de bytes medidos for menor. Se o custo dos metadados ou da estrutura superar a redução dos termos, registrar resultado negativo.

## Arquivos
- Protocolo: `fundamentals/protocol-reversal-orbit-compression.md`
- Verificador: `scripts/verify_stage583cz3ah7_501_reversal_compression.py`
- Testes: `scripts/tests/test_stage583cz3ah7_501_reversal_compression.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-501.yml`

## Limites
Codificação lossless do censo finito AH.494, condicionada à simetria AH.500. Não é invariante topológico nem alegação de compressão universal.


## Resultado experimental obtido

A CI `50127268067` concluiu o verificador principal e publicou o artefato `ah501-reversal-orbit-compression` (ID `17151210766`, SHA-256 `f7dd84c23b9e381604e5424b90c35b156b2269e29ddcc28320ce485dd122bf6d`). O arquivo `result.json` foi inspecionado.

- Reconstrução exata: **sim**, os oito histogramas originais foram recuperados.
- Classes armazenadas: 6 de 8.
- Termos de suporte armazenados: 183 de 348 (redução de 165 termos, 47,4%).
- JSON compacto: 3.781 → 2.474 bytes (economia de 1.307 bytes; 34,6%).
- gzip determinístico: 1.266 → 915 bytes (economia de 351 bytes; 27,7%).
- Total do censo: 828.696 trocas dirigidas.

A redução é real para os esquemas e o censo testados, inclusive após incluir metadados. Não é uma afirmação universal de compressão.

**Estado:** o verificador, resumo e upload do artefato terminaram com sucesso; o passo de testes unitários ainda estava em execução na última consulta. Homologação final aguarda o encerramento desse passo.


## Homologação final

A CI `50127268067` terminou com conclusão `success`: verificador, resumo, artefato e testes unitários aprovados. O artefato `17151210766` foi inspecionado e contém os resultados quantitativos acima. A etapa AH.501 está homologada.
