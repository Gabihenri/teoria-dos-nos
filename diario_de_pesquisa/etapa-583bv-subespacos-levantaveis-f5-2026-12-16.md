# Etapa 583-BV — subespaços levantáveis independentes da base local

**Data:** 16/12/2026  
**Base:** Etapa 583-BU, commit 619e4b28c91a7d1b888b47b7ee48e4fcd3537276.  
**Estado:** homologada; workflow específico aprovado.

## 1. Objetivo

A Etapa BU testou separadamente os vetores de uma base escolhida para cada complemento. A lista de 71 vetores obstruídos dependia dessa base. Nesta etapa, substituímos essa contagem por um cálculo de posto invariável sob mudanças de base no complemento de origem, mantendo fixos os complementos de origem e de destino.

## 2. Formulação linear

Para cada célula (i,j), seja W o espaço de coordenadas proibidas do par de ações (x,y). Definimos:
- B: C_ij -> W, a obstrução das imagens dos representantes;
- L: D_ij -> W, a obstrução produzida por correções no denominador D_ij=F_(i+1,j)+F_(i,j+1).

Uma classe v em C_ij admite correção simultânea se e somente se B(v) pertence a Im(L). Logo o subespaço de classes corrigíveis é
K_ij = ker(C_ij -> W/Im(L)),
e
dim K_ij = dim C_ij - rank([L B]) + rank(L).

O posto foi calculado por eliminação esparsa exata em F5. Diferentemente da contagem de vetores individuais da Etapa BU, o núcleo K_ij é intrínseco à aplicação linear para os complementos fixos e não depende da base escolhida dentro de C_ij.

## 3. Resultados certificados

- Dimensão total da base global: 1.579.
- Soma das dimensões dos subespaços levantáveis K_ij: **1.526**.
- Posto total das obstruções induzidas: **53**.
- As únicas células com obstrução não nula são:
  - (0,0): posto 5; dim K_00 = 70 (de 75).
  - (0,1): posto 9; dim K_01 = 62 (de 71).
  - (0,2): posto 9; dim K_02 = 62 (de 71).
  - (1,0): posto 10; dim K_10 = 63 (de 73).
  - (2,0): posto 10; dim K_20 = 63 (de 73).
  - (3,0): posto 10; dim K_30 = 63 (de 73).
- Nas outras 19 células, K_ij coincide com todo C_ij.

A diferença em relação à Etapa BU é significativa: havia 71 vetores da base escolhida que não admitiam correção individual, mas o posto da obstrução é 53. Combinações lineares entre esses vetores podem cancelar obstruções; portanto, 71 não é a dimensão de uma obstrução intrínseca.

## 4. Limites

O resultado é independente da base escolhida dentro de cada C_ij, mas ainda depende dos complementos concretos escolhidos em BS e da decomposição-alvo congelada. Não resolve as equações acopladas para uma transformação global U=I+N com U^{-1}xU e U^{-1}yU simultaneamente em forma estritamente adjacente. A estabilidade dos subespaços K_ij sob mudanças dos complementos-alvo também não é afirmada.

## 5. Reprodutibilidade

- Script: scripts/borromean_stage583bv_gauge_subspace_f5.py.
- Workflow: .github/workflows/borromean-stage583bv-gauge-subspace-f5.yml.
- CI específica: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49705751068, aprovada.
- Artefato: borromean-stage583bv-gauge-subspace-f5 (ID 16956668530; SHA-256 25cd0c3c777737eae1951e09174da4bd22c04aa0a4602d17d5df9323d0d3cb0d).
- Entrada arquivada: SHA-256 819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533.
