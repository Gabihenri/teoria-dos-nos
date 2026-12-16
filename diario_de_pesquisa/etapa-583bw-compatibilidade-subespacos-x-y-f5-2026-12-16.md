# Etapa 583-BW — compatibilidade dos subespaços levantáveis sob x e y

**Data:** 16/12/2026  
**Base:** Etapa 583-BV, commit 6d529fe68f986719549dd699992346120cae84bc.  
**Estado:** implementação publicada; aguardando CI.

## 1. Pergunta

Os subespaços localmente levantáveis K_ij, construídos em 583-BV, são compatíveis entre si sob as duas ações? Em outras palavras, quando uma classe de K_ij avança por x ou y no quociente associado, sua imagem permanece no subespaço levantável da célula de destino?

## 2. Método

Para cada célula, o programa reconstrói uma base do núcleo K_ij da obstrução emparelhada (x,y) módulo as correções em D_ij. O núcleo é obtido por eliminação esparsa exata em F5, preservando relações lineares entre as colunas de obstrução.

Em seguida, usa os mapas induzidos no graduado associado:
- x: G_ij -> G_(i+1,j);
- y: G_ij -> G_(i,j+1).

As imagens são reduzidas módulo K_(i+1,j) e K_(i,j+1), respectivamente. A aplicação emparelhada mede a falha simultânea de compatibilidade:
K_ij -> (G_(i+1,j)/K_(i+1,j)) ⊕ (G_(i,j+1)/K_(i,j+1)).
Seu núcleo é o maior subespaço de K_ij cujas duas imagens permanecem localmente levantáveis.

## 3. Limites

O teste é invariável sob mudança de base dentro de cada K_ij, mas depende dos complementos concretos BS/BT e das definições locais de K de 583-BV. Não resolve as equações não lineares de conjugação para uma mudança global U=I+N, nem prova que a compatibilidade dos subespaços K seja suficiente para tal U. O resultado será uma obstrução/compatibilidade necessária dentro da decomposição fixada.

## 4. Resultados

Os postos separados de x e y, o posto emparelhado e as dimensões dos maiores subespaços simultaneamente compatíveis serão publicados no certificado após a execução.

## 5. Reprodutibilidade

- Script: scripts/borromean_stage583bw_compatibility_f5.py.
- Workflow: .github/workflows/borromean-stage583bw-compatibility-f5.yml.
- Entrada arquivada: SHA-256 819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533.
