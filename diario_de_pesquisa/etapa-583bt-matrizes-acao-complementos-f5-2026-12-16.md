# Etapa 583-BT — matrizes de ação nos complementos bifiltrados sobre F5

**Data:** 16/12/2026  
**Base:** Etapa 583-BS, commit 294e9fd7aa5d62e97b7c754997bc729b9e4179ad.  
**Estado:** homologada; CI específica aprovada.

## 1. Objetivo e método

Usamos a base vetorial global certificada em 583-BS para calcular as matrizes de x e y em blocos indexados pelos 25 complementos C_ij. O algoritmo reconstrói os complementos determinísticos, monta uma eliminação esparsa com coordenadas na base global e resolve exatamente as coordenadas de x(v) e y(v) para cada vetor da base. Para cada par de células, calcula o posto do bloco correspondente.

## 2. Resultados certificados

A base global tem dimensão e posto 1.579. As matrizes possuem:

- x: 30 blocos não nulos e 1.868 entradas não nulas.
- y: 39 blocos não nulos e 2.361 entradas não nulas.
- Violações de suporte: zero para ambos os operadores.

Os postos dos blocos adjacentes de x, com fonte (i,j) e alvo (i+1,j), são:

```text
73 58 58 58 58
73 58 58 58 58
73 58 58 58 58
73 58 58 58 58
```

Os postos dos blocos adjacentes de y, com fonte (i,j) e alvo (i,j+1), são:

```text
71 71 71 71
58 58 58 58
58 58 58 58
58 58 58 58
58 58 58 58
```

Há também blocos não adjacentes não nulos. Para x, eles ocorrem na primeira linha de fontes: postos 2 nos alvos (1,1) a (1,4) a partir de (0,0), e postos 9 nos alvos (1,2) a (1,4) a partir de (0,1), (1,3) e (1,4) a partir de (0,2), e (1,4) a partir de (0,3).

Para y, além dos blocos adjacentes, há postos 4 de (0,0) para (0,2), (0,3), (0,4) e (4,1); postos 3 de (0,0) para (4,2), (4,3), (4,4); e postos 10 de cada (i,0), i=1,...,4, para (i,2), (i,3), (i,4).

## 3. Interpretação

Os testes confirmam exatamente os suportes da bifiltração: x(C_ij) está contido em F_(i+1,j) e y(C_ij) está contido em F_(i,j+1). Entretanto, a presença de blocos não adjacentes mostra que a escolha determinística de complementos não produz uma graduação estrita em que x e y avancem apenas uma célula. Isso é compatível com uma filtragem por quadrantes, mas não com a afirmação de que cada C_ij seja estável. Os postos dos blocos descrevem as extensões na base escolhida; não identificam, isoladamente, fatores indecomponíveis como módulos.

## 4. Reprodutibilidade

- Script: scripts/borromean_stage583bt_block_action_f5.py.
- Workflow: .github/workflows/borromean-stage583bt-block-action-f5.yml.
- CI específica: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49704579477, aprovada.
- Artefato: borromean-stage583bt-block-action-f5 (ID 16956703091).
- SHA-256 da entrada: 819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533.
