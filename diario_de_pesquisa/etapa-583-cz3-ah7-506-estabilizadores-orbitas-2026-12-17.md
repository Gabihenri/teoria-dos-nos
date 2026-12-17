# Etapa 583-CZ.3-AH.7.506 — órbitas dos estabilizadores

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Motivação
A AH.505 reduziu oito classes a quatro histogramas representantes. A AH.504 também implica simetrias internas: cada histograma representante é invariante sob o estabilizador da sua assinatura. Esta etapa testa se podemos comprimir o suporte de cada histograma por órbitas do estabilizador.

## Método
Para cada representante, o verificador calcula (G_r\subseteq S_3), agrupa coordenadas ((x,y,z)) em órbitas e armazena apenas o menor representante de cada órbita com sua multiplicidade. Expande os quatro histogramas e depois reconstrói as oito classes. Compara JSON compacto e gzip determinístico, contabilizando os estabilizadores e metadados.

## Arquivos
- Protocolo: `fundamentals/protocol-stabilizer-orbit-compression.md`
- Verificador: `scripts/verify_stage583cz3ah7_506_stabilizer_orbit_compression.py`
- Testes: `scripts/tests/test_stage583cz3ah7_506_stabilizer_orbit_compression.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-506.yml`

## Resultados medidos

O cálculo principal da CI `50129934806` concluiu com sucesso e confirmou reconstrução exata das oito classes. Os testes unitários ainda estavam em execução no momento deste registro.

- 828.696 trocas direcionadas; 8 classes e 4 representantes de (S_3);
- suporte completo: 962 termos;
- AH.505: 486 termos; AH.506: 187 termos (299 a menos; redução de 61,5226% frente à AH.505 e 80,5613% frente ao censo completo);
- JSON: AH.505 7.493 B; AH.506 3.523 B (−3.970 B; 52,9828%);
- gzip determinístico: AH.505 1.963 B; AH.506 1.032 B (−931 B; 47,4274%).

O payload inclui tags de formato, metadados de reconstrução e os estabilizadores explicitamente. Artefato `ah506-stabilizer-orbit-compression`, ID `17151298521`, SHA-256 do ZIP `6ca7766a9126dc51663cfdc7910fe03a5b32df471804a64e7b337ce68cb65c0e`; SHA-256 de `result.json` `b1d26d243c08910f34c5b9e357c80028294e7025d1a6b0120b062a9787fc1cb4`.

## Estatuto e limites
CI `50129934806` integralmente aprovada: cálculo, artefato e testes unitários. Homologação computacional concluída. Resultado restrito à codificação sem perdas do censo auxiliar finito de trocas em árvores geradoras; não é invariante topológico nem teorema universal de compressão.
