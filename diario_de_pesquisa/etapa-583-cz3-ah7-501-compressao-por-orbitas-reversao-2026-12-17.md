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
