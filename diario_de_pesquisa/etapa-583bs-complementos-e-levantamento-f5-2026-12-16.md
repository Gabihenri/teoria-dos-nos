# Etapa 583-BS — complementos explícitos e teste de levantamento sobre F5

**Data:** 16/12/2026  
**Base:** Etapa 583-BR, commit documental b69429da7f7857eda5ff825625f010666de9719e.  
**Estado:** homologada; workflow específico e testes gerais aprovados.

## 1. Objetivo

A Etapa BR encontrou a soma das dimensões dos quocientes associados igual a dim Q = 1579. Aqui testamos uma afirmação mais forte: escolher complementos vetoriais C_ij de F_(i+1,j)+F_(i,j+1) em F_ij, e verificar se a união de suas bases forma uma base de Q.

## 2. Método

Para cada célula, o algoritmo inicia uma base escalonada sobre F5 com as colunas dos dois subespaços sucessores. Em seguida, percorre as colunas de F_ij, selecionando exatamente as que aumentam o posto. Os vetores selecionados constituem um complemento do denominador dentro de F_ij.

Depois, reúne os vetores escolhidos nas 25 células e calcula novamente o posto, agora em Q. O procedimento usa eliminação esparsa exata em F5, com pivôs determinísticos.

## 3. Resultados certificados

A matriz das dimensões dos complementos locais é

```text
75 71 71 71 71
73 58 58 58 58
73 58 58 58 58
73 58 58 58 58
73 58 58 58 58
```

A soma é exatamente **1.579**. O posto global dos 1.579 vetores selecionados também é **1.579**, igual a dim Q. Portanto, a união dos complementos locais é uma base vetorial explícita de Q.

Em cada uma das 25 células, o posto do denominador F_(i+1,j)+F_(i,j+1), acrescido dos vetores selecionados, coincide com dim F_ij. Os 25 testes locais e o teste global foram aprovados.

- Campo: F5; grupo de restrição: P = C5 x C5.
- Dimensão de Q: 1.579.
- Vetores selecionados: 1.579.
- Posto global: 1.579.
- SHA-256 da entrada: 819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533.
- Certificado: certificados/borromean_stage583bs_complement_lifting_f5.json.

## 4. Interpretação e limites

O resultado transforma a igualdade dimensional da etapa BR numa realização efetiva: escolhidos os complementos de maneira determinística, seus vetores formam uma base de espaços vetoriais de Q. Isso não prova que cada complemento seja estável sob x, y, ou sob o grupo H, e não implica uma decomposição como módulos. O problema seguinte é medir explicitamente como as imagens dos vetores dessa base se distribuem entre os blocos escolhidos.

## 5. Reprodutibilidade

- Script: scripts/borromean_stage583bs_complement_lifting_f5.py.
- Workflow: .github/workflows/borromean-stage583bs-complement-lifting-f5.yml.
- Execução específica: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49702073050, aprovada.
- Testes gerais: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49702072898, aprovados.
- Artefato CI: borromean-stage583bs-complement-lifting-f5 (ID 16955542389).
