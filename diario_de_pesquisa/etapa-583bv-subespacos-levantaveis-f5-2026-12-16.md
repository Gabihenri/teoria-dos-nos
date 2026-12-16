# Etapa 583-BV — subespaços levantáveis independentes da base local

**Data:** 16/12/2026  
**Base:** Etapa 583-BU, commit 619e4b28c91a7d1b888b47b7ee48e4fcd3537276.  
**Estado:** implementação publicada; aguardando CI.

## 1. Objetivo

A Etapa BU testou separadamente os vetores de uma base escolhida para cada complemento. A lista de 71 vetores obstruídos dependia dessa base. Nesta etapa, substituímos essa contagem por um cálculo de posto que é invariável sob mudanças de base no complemento de origem, mantendo fixos os complementos de origem e de destino.

## 2. Formulação linear

Para cada célula (i,j), seja W o espaço de coordenadas proibidas do par de ações (x,y). Definimos:
- B: C_ij -> W, a obstrução das imagens dos representantes;
- L: D_ij -> W, a obstrução produzida por correções no denominador D_ij=F_(i+1,j)+F_(i,j+1).

Uma classe v em C_ij admite correção simultânea se e somente se B(v) pertence a Im(L). Logo o subespaço de classes corrigíveis é
K_ij = ker(C_ij -> W/Im(L)),
e
dim K_ij = dim C_ij - rank([L B]) + rank(L).

O programa calcula exatamente esse posto em F5 por eliminação esparsa. Isso permite misturas lineares arbitrárias dos vetores da origem, ao contrário do teste individual de BU.

## 3. Limites

O resultado é independente da base escolhida dentro de cada C_ij, mas ainda depende dos complementos concretos escolhidos em BS e da decomposição-alvo congelada. Não resolve as equações acopladas para uma transformação global U=I+N com U^{-1}xU e U^{-1}yU simultaneamente em forma estritamente adjacente. A estabilidade dos subespaços K_ij sob mudanças dos complementos-alvo também não é afirmada.

## 4. Resultados

Os postos das obstruções induzidas e as dimensões de K_ij serão registrados no certificado após a CI.

## 5. Reprodutibilidade

- Script: scripts/borromean_stage583bv_gauge_subspace_f5.py.
- Workflow: .github/workflows/borromean-stage583bv-gauge-subspace-f5.yml.
- Entrada arquivada: SHA-256 819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533.
