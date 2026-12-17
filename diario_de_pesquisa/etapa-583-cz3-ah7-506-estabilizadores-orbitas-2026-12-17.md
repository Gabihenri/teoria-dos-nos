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

## Estatuto
Em validação automatizada. A redução adicional é uma hipótese operacional; não se presume ganho de bytes. Escopo: censo auxiliar finito de trocas em árvores geradoras, sem alegação de invariante topológico.
