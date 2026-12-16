# Etapa 583-CY — orçamento da dimensão do espaço de ciclos

**Data:** 16/12/2026  
**Estado:** homologada; CI 49728602280 aprovada; artefato 16966589977 auditado independentemente.

## Resultado principal

A soma das dimensões dos espaços de ciclos dos 40.709 componentes não triviais é:

\\[
\\boxed{\\sum_i \\beta_i=E-V+C=1.210.834}.
\\]

Aqui \\(\\beta_i=e_i-v_i+1\\) é o número ciclomático de cada componente conexa, igual à dimensão do espaço de ciclos do grafo. A identidade global foi verificada com os totais ponderados homologados em 583-CX:
- arestas (E=2.984.225);
- vértices (V=1.814.100);
- componentes (C=40.709).

Logo (E-V+C=1.210.834), exatamente igual à soma das 26 contribuições de classe, ponderadas pelas multiplicidades.

## Contribuição por família de multiplicidade

| Multiplicidade por classe | Classes | Componentes | Dimensão total do espaço de ciclos |
|---:|---:|---:|---:|
| 1 | 4 | 4 | 451.524 |
| 35 | 8 | 280 | 640.360 |
| 45 | 1 | 45 | 7.650 |
| 1.365 | 1 | 1.365 | 12.285 |
| 1.505 | 2 | 3.010 | 7.525 |
| 2.485 | 3 | 7.455 | 59.640 |
| 2.870 | 2 | 5.740 | 25.830 |
| 3.010 | 1 | 3.010 | 6.020 |
| 3.735 | 1 | 3.735 | 0 |
| 5.235 | 1 | 5.235 | 0 |
| 5.415 | 2 | 10.830 | 0 |
| **Total** | **26** | **40.709** | **1.210.834** |

As quatro componentes gigantes, embora sejam apenas quatro, concentram 451.524 dimensões de ciclo (37,29% do total). A família de multiplicidade 35 contribui com 640.360 (52,87%). Juntas, essas duas famílias respondem por aproximadamente 90,16% da dimensão total do espaço de ciclos.

As classes de multiplicidades 3.735, 5.235 e 5.415 são árvores: apesar de reunirem 19.800 componentes, sua dimensão de ciclo é zero.

## Auditoria

O verificador recalculou \\(\\beta=e-(r+c)+1\\) para cada um dos 26 representantes, ponderou por multiplicidade e comparou o total com (E-V+C). Conferiu ainda a soma das contribuições por família de multiplicidade e os totais globais de vértices, arestas e componentes. Todas as identidades passaram.

- CI: [49728602280](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49728602280), conclusão success.
- Artefato: 16966589977, `borromean-stage583cy-cycle-space-budget-f5`.
- SHA-256 do ZIP: `5e1f0e450a4b1ee6a4011132c7e975cb647710694251b7e63485c1beef77507e`.
- SHA-256 do JSON de entrada 583-CX: `329dd68d37d14ef4541570a54d64d69131d9e083d5159a66befc7c42435c4f33`.
- SHA-256 do ZIP 583-CX: `d8f286b7cbb420f600bad07ffbab7c87475751c9ce6a9ea0b30e3729a56094b4`.
- SHA-256 da fonte original: `819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533`.
- SHA-256 das equações comprimidas: `ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215`.

## Arquivos

- `scripts/borromean_stage583cy_cycle_space_budget.py`
- `.github/workflows/verify-stage583cy.yml`
- `certificados/borromean_stage583cy_cycle_space_budget_f5.json`

## Limites

A dimensão do espaço de ciclos do grafo é um invariante combinatório de incidência. Ela não é a nulidade da matriz de coeficientes sobre F5 e não fornece, por si, equivalência matricial geral, conjugação não linear, levantamento de soluções linearizadas ou equivalência geométrica do sistema de origem.
