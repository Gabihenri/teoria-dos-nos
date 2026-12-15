# Etapa 425 — componentes conexas da fronteira semissimplicial — 15/12/2026

## Objetivo

Decompor o subcomplexo de fronteira semissimplicial do núcleo compacto em componentes conexas, preparando a inclusão em cadeias.

## Construção e correção

O verificador reutiliza os 3496 flags baricêntricos e o quociente pelas identificações das faces coladas. Extrai os simplexos de fronteira, calcula as componentes do 1-esqueleto e atribui arestas e faces usando suas incidências de dimensão imediatamente inferior.

A primeira versão do script continha um erro: atribuía faces às componentes consultando o mapa de componentes de vértices com identificadores de arestas. A correção usa o mapa de componentes das arestas. A versão corrigida foi publicada; a verificação observada das contagens e da homologia está registrada na Etapa 426.

## Resultado corrigido

A fronteira total tem 96 vértices, 288 arestas e 192 faces. A decomposição observada na Etapa 426 é:

| Componente | V | E | F | (chi) |
|---|---:|---:|---:|---:|
| 1 | 12 | 36 | 24 | 0 |
| 2 | 72 | 216 | 144 | 0 |
| 3 | 12 | 36 | 24 | 0 |

A expectativa anterior de três componentes com (32,96,64) células cada estava incorreta e foi retirada. As três componentes são conexas; a Etapa 426 verificou que cada uma tem Betti (1,2,1) sobre (mathbb F_2,mathbb F_3,mathbb F_{1000003}).

## Limites

- Os rótulos combinatórios ainda não foram associados aos rótulos 1, 2 e 3 dos links reconstruídos separadamente.
- Não foi calculada a aplicação induzida (H_1(T_i;mathbb Z)\to H_1(M;mathbb Z)).
- Não foram identificados meridianos, longitudes preferenciais ou caminhos-base.
- Os cálculos de homologia da Etapa 426 são sobre três corpos finitos, não Smith normal form integral do complexo de fronteira.

## Arquivos

- Verificador: `scripts/borromean_stage425_boundary_cusp_components.py`.
- Certificado corrigido: `certificados/borromean_stage425_boundary_cusp_components.json`.
- Workflow: `.github/workflows/borromean-stage425.yml`.
- Verificação homológica observada: [Etapa 426, execução 49526619038](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49526619038).

**Classificação:** decomposição em três componentes conexas, com contagens celulares corrigidas por evidência posterior; não é o mapa periférico em homologia.
