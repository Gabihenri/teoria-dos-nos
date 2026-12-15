# Etapa 428 — mapas induzidos em H1 sobre corpos finitos — 15/12/2026

## Objetivo

Calcular as aplicações induzidas pela inclusão de cada componente da fronteira no núcleo compacto:
\[
H_1(T_i;\mathbb F_p)\longrightarrow H_1(M;\mathbb F_p),
\]
para (p=2,3,1000003).

## Método

O verificador constrói árvores geradoras determinísticas do 1-esqueleto global e de cada componente da fronteira. As arestas fora das árvores dão coordenadas para ciclos fundamentais. As fronteiras das 2-células são projetadas nessas coordenadas; a homologia é o quociente do espaço de ciclos pela imagem de (d_2), calculado por redução modular exata. Os ciclos de cada componente são incluídos como cadeias no núcleo e reduzidos nas coordenadas do quociente global.

## Resultados observados

GitHub Actions run [49527142293](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49527142293), job `verify-stage428`: **success**. Log: `Stage 428: PASS`.

Em cada corpo, (dim H_1(M;mathbb F_p)=3) e cada componente tem (dim H_1(T_i;mathbb F_p)=2). As colunas das matrizes de inclusão (bases algorítmicas, específicas de cada corpo) foram:

- (mathbb F_2):
  - componente 1: ((1,0,0),(0,0,0));
  - componente 2: ((0,0,0),(0,0,1));
  - componente 3: ((1,1,0),(0,0,0)).
- (mathbb F_3):
  - componente 1: ((1,0,0),(2,0,0));
  - componente 2: ((0,0,0),(0,0,1));
  - componente 3: ((2,1,0),(1,2,0)).
- (mathbb F_{1000003}):
  - componente 1: ((1,0,0),(2,0,0));
  - componente 2: ((0,0,0),(0,0,1));
  - componente 3: ((1000002,1,0),(1000001,2,0)).

Todas as nove matrizes têm posto 1. Portanto, para cada componente e em cada corpo testado, núcleo e imagem têm dimensão 1.

## Interpretação e limites

O posto 1 é compatível com o padrão esperado para a inclusão de um toro periférico no exterior de um enlace: uma direção homológica é anulada e outra sobrevive. Não se identificou qual direção é o meridiano ou a longitude. As matrizes não devem ser comparadas entrada a entrada entre corpos, pois as bases algorítmicas são escolhidas separadamente.

Ainda não foi calculado o mapa integral (H_1(T_i;\mathbb Z)\to H_1(M;\mathbb Z)), nem a forma normal de Smith. Também faltam a correspondência dos três componentes combinatórios com os links geométricos rotulados e os caminhos-base periféricos.

## Arquivos

- Verificador: `scripts/borromean_stage428_induced_h1_maps_finite_fields.py`.
- Certificado numérico: `certificados/borromean_stage428_induced_h1_maps_finite_fields.json`.
- Workflow: `.github/workflows/borromean-stage428.yml`.

**Classificação:** mapa induzido calculado e verificado sobre três corpos finitos; posto 1 certificado nesses corpos. Não é ainda um resultado integral.
