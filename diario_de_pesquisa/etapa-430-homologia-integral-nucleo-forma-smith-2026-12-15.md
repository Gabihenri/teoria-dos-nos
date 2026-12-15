# Etapa 430 — homologia integral do núcleo compacto por forma de Smith — 15/12/2026

## Objetivo

Calcular (H_1(M;\mathbb Z)) integralmente, sem inferir ausência de torsão apenas a partir de um conjunto finito de corpos.

## Método

A partir do complexo semissimplicial da Etapa 427, o verificador constrói uma árvore geradora determinística do 1-esqueleto. As arestas fora da árvore fornecem coordenadas integrais para o reticulado de ciclos. Cada fronteira de 2-célula é projetada nessas coordenadas, produzindo uma matriz inteira de relações. A forma normal de Smith dessa matriz determina o posto e os fatores invariantes de torsão de (H_1).

A matriz inteira tem dimensão (673\times1248). Antes do cálculo de Smith, o programa verifica que cada fronteira de 2-célula é um ciclo e compara o posto modular da matriz em três corpos.

## Resultado verificado

GitHub Actions [run 49527573312](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49527573312), job `verify-stage430`: **success**.

- Núcleo: (C_0,C_1,C_2,C_3=(128,800,1248,576)).
- Posto do 1-esqueleto: (673) ciclos fundamentais.
- Matriz integral de relações: (673\times1248).
- Forma de Smith: 670 fatores diagonais não nulos; todos são unidades.
- Fatores invariantes não unitários: nenhum.
- Postos modulares de verificação: 670 em (mathbb F_2,mathbb F_3,mathbb F_{1000003}).

Portanto, para o complexo compacto modelado:
\[
\boxed{H_1(M;\mathbb Z)\cong\mathbb Z^3.}
\]

A conclusão integral decorre da forma de Smith, não apenas dos três testes modulares.

## Limites

Esta etapa não calcula ainda os mapas integrais (H_1(T_i;\mathbb Z)\to H_1(M;\mathbb Z)), não identifica meridianos e longitudes e não associa os rótulos combinatórios da fronteira aos componentes geométricos. Também não calcula homologia superior nem produtos de cohomologia.

## Arquivos

- Verificador: `scripts/borromean_stage430_integral_core_h1_smith.py`.
- Certificado: `certificados/borromean_stage430_integral_core_h1_smith.json`.
- Workflow: `.github/workflows/borromean-stage430.yml`.

**Classificação:** homologia integral (H_1) do núcleo calculada exatamente e CI aprovada.
