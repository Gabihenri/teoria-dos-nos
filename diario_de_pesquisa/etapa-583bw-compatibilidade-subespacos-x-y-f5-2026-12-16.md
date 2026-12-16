# Etapa 583-BW — compatibilidade dos subespaços levantáveis sob x e y

**Data:** 16/12/2026  
**Base:** Etapa 583-BV, commit 6d529fe68f986719549dd699992346120cae84bc.  
**Estado:** homologada; CI específica aprovada.

## 1. Pergunta

Os subespaços localmente levantáveis K_ij, construídos em 583-BV, são compatíveis entre si sob as duas ações? Quando uma classe de K_ij avança por x ou y no quociente associado, sua imagem permanece no subespaço levantável da célula de destino?

## 2. Método

Para cada célula, o programa reconstrói uma base do núcleo K_ij da obstrução emparelhada (x,y) módulo as correções em D_ij. O núcleo é obtido por eliminação esparsa exata em F5, preservando as relações lineares entre as colunas de obstrução.

Em seguida, usa os mapas induzidos no graduado associado:
- x: G_ij -> G_(i+1,j);
- y: G_ij -> G_(i,j+1).

As imagens são reduzidas módulo K_(i+1,j) e K_(i,j+1). A aplicação emparelhada mede a falha simultânea:
K_ij -> (G_(i+1,j)/K_(i+1,j)) ⊕ (G_(i,j+1)/K_(i,j+1)).
Seu núcleo é o maior subespaço de K_ij cujas duas imagens permanecem localmente levantáveis.

A execução inicial revelou que a redução por pivôs do espaço de correções precisava eliminar todos os pivôs, mesmo quando restavam coordenadas não-pivô menores. O redutor foi corrigido e a execução final repetida; somente os resultados da execução final são considerados abaixo.

## 3. Resultados certificados

- Soma das dimensões localmente levantáveis: **1.526**.
- Soma das dimensões simultaneamente compatíveis com x e y: **1.518**.
- Soma dos postos de obstrução separados de x: **8**.
- Soma dos postos de obstrução separados de y: **8**.
- Posto emparelhado total: **8**.
- A única célula com obstrução é (0,0): K_00 tem dimensão 70; o maior subespaço cujas imagens por ambas as ações permanecem nos K-alvos tem dimensão **62**.
- Nas outras 24 células, o subespaço localmente levantável inteiro é compatível com as duas ações.

Na célula (0,0), as obstruções de x e y têm o mesmo posto e o posto emparelhado também é 8: as duas condições não somam 16 restrições independentes. O fenômeno de incompatibilidade está concentrado no topo da bifiltração.

## 4. Interpretação e limites

A compatibilidade local propaga-se integralmente em 24 das 25 células. No topo (0,0), há uma subdimensão 8 que não permanece simultaneamente nos subespaços levantáveis dos dois alvos; resta um subespaço de dimensão 62.

Isso é uma compatibilidade dos subespaços K definidos com os complementos fixos de BS/BT. Não prova a existência de uma mudança global de base U=I+N que elimine todos os blocos não adjacentes, nem prova uma obstrução intrínseca sob todas as escolhas de complementos. A equação de conjugação global ainda é uma etapa separada.

## 5. Reprodutibilidade

- Script: scripts/borromean_stage583bw_compatibility_f5.py.
- Workflow: .github/workflows/borromean-stage583bw-compatibility-f5.yml.
- CI específica: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49706339316, aprovada.
- Artefato: borromean-stage583bw-compatibility-f5 (ID 16958051058; SHA-256 714c05275d81e994a0e4c8103fa2630487f7e366adb8bdf1b34cf2fd60cccead).
- Entrada arquivada: SHA-256 819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533.
