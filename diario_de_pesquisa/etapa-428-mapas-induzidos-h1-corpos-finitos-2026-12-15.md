# Etapa 428 — mapas induzidos em H1 sobre corpos finitos — 15/12/2026

## Objetivo

Calcular, pela primeira vez, as aplicações induzidas pela inclusão de cada componente da fronteira no núcleo compacto:
\[
H_1(T_i;\mathbb F_p)\longrightarrow H_1(M;\mathbb F_p),
\]
para (p=2,3,1000003).

## Método

O verificador constrói uma árvore geradora determinística do 1-esqueleto global e de cada componente da fronteira. As arestas não pertencentes à árvore fornecem coordenadas integrais para ciclos fundamentais. As fronteiras das 2-células são projetadas nessas coordenadas, e a homologia é calculada como o quociente do espaço de ciclos pela imagem de (d_2), por redução modular exata.

Em cada corpo, o algoritmo escolhe complementos determinísticos para as imagens de (d_2), obtendo bases algorítmicas de (H_1). Os ciclos das componentes são então incluídos como cadeias no núcleo e reduzidos nas coordenadas do quociente global.

## Interpretação e limites

As matrizes produzidas são matrizes de (H_1(T_i;\mathbb F_p)\to H_1(M;\mathbb F_p)) nas bases algorítmicas escolhidas. Não são bases meridiano-longitude e os coeficientes dependem das escolhas de complemento. Comparar matrizes entre corpos sem transportar explicitamente as bases não constitui, por si só, um certificado integral.

A etapa não calcula (H_1(T_i;\mathbb Z)\to H_1(M;\mathbb Z)), não calcula Smith normal form e não identifica os componentes combinatórios com os rótulos geométricos dos links de cúspide. Não se inferem meridianos, longitudes preferenciais ou caminhos-base.

## Arquivos

- Verificador: `scripts/borromean_stage428_induced_h1_maps_finite_fields.py`.
- Certificado: `certificados/borromean_stage428_induced_h1_maps_finite_fields.json`.
- Workflow: `.github/workflows/borromean-stage428.yml`.

**Classificação:** cálculo efetivo dos mapas induzidos em homologia com coeficientes em três corpos finitos, condicionado à execução bem-sucedida do workflow.
