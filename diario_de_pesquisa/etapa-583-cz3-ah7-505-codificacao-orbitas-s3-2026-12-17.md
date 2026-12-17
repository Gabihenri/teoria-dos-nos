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

## Resultados medidos

A CI `50129328194` concluiu com sucesso o verificador, o artefato e os quatro testes unitários. A reconstrução das oito classes foi exata.

- 828.696 trocas direcionadas;
- 8 classes originais agrupadas em 4 órbitas de (S_3);
- 962 termos de suporte no censo completo e 486 termos armazenados (redução de 476; 49,480249%);
- JSON compacto: 13.614 B → 7.493 B (economia de 6.121 B; 44,961069%);
- gzip determinístico: 3.232 B → 1.963 B (economia de 1.269 B; 39,263614%).

A contabilidade inclui rótulos de formato, chaves de classes/representantes e metadados completos de reconstrução; gzip usa `mtime=0`. Artefato `ah505-s3-orbit-compression`, ID `17151019073`, SHA-256 `4fecb23f9cc77ec75d967576e62f8fd231cbd5fab32cc0e63d1b4d9e96a0fbc0`.

## Estatuto e limites
Homologação computacional da codificação sem perdas para este censo auxiliar finito. A economia é específica dos esquemas medidos; não é invariante topológico nem teorema universal de compressão.
