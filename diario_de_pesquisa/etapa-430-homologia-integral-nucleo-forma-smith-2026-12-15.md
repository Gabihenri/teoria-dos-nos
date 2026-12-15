# Etapa 430 — homologia integral do núcleo compacto por forma de Smith — 15/12/2026

## Objetivo

Calcular (H_1(M;\mathbb Z)) integralmente, sem inferir ausência de torsão apenas a partir de um conjunto finito de corpos.

## Método

A partir do complexo semissimplicial da Etapa 427, o verificador constrói uma árvore geradora determinística do 1-esqueleto. As arestas fora da árvore fornecem coordenadas integrais para o reticulado de ciclos. Cada fronteira de 2-célula é projetada nessas coordenadas, produzindo uma matriz inteira de relações. A forma normal de Smith dessa matriz determina o posto e os fatores invariantes de torsão de (H_1).

A matriz prevista tem 673 linhas e 1248 colunas. Antes do cálculo de Smith, o programa verifica que cada fronteira de 2-célula é um ciclo e compara o posto modular da matriz em três corpos.

## Resultado a ser certificado

O resultado numérico não deve ser presumido: o certificado JSON será escrito pelo próprio verificador apenas se a forma de Smith confirmar posto 670 e ausência de fatores invariantes não unitários. Nesse caso, (H_1(M;\mathbb Z)\cong\mathbb Z^3).

## Limites

Esta etapa calcula apenas a homologia integral do núcleo compacto. Não calcula ainda os mapas integrais (H_1(T_i;\mathbb Z)\to H_1(M;\mathbb Z)), não identifica meridianos e longitudes e não associa os rótulos combinatórios da fronteira aos componentes geométricos. O cálculo de Smith depende da execução integral do verificador.

## Arquivos

- Verificador: `scripts/borromean_stage430_integral_core_h1_smith.py`.
- Certificado: `certificados/borromean_stage430_integral_core_h1_smith.json`.
- Workflow: `.github/workflows/borromean-stage430.yml`.

**Classificação:** cálculo integral exato de (H_1) do núcleo, condicionado à execução concluída.
