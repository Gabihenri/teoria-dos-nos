# Etapa 583-CZ.3-AH.7.505 — codificação por órbitas de S3

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Motivação
A AH.504 estabeleceu a covariância dos histogramas tridimensionais sob os geradores de (S_3). A presente etapa testa se quatro representantes canônicos (um por peso de Hamming) bastam para reconstruir sem perdas as oito classes.

## Método
O verificador constrói o censo AH.504, armazena os histogramas dos representantes ordenados e reconstrói as demais classes por permutações coordenadas. Compara cada histograma reconstruído termo a termo com o original. Mede bytes reais de JSON compacto e gzip determinístico, incluindo metadados completos de reconstrução.

## Arquivos
- Protocolo: `fundamentals/protocol-s3-orbit-compression.md`
- Verificador: `scripts/verify_stage583cz3ah7_505_s3_orbit_compression.py`
- Testes: `scripts/tests/test_stage583cz3ah7_505_s3_orbit_compression.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-505.yml`

## Estatuto
A etapa está em validação automatizada. Não se presume economia até a comparação de bytes efetivos. Mesmo com economia, o resultado é uma codificação sem perdas do censo auxiliar finito, não um invariante topológico.
