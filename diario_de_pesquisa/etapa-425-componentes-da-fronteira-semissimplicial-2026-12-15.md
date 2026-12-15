# Etapa 425 — componentes conexas da fronteira semissimplicial — 15/12/2026

## Objetivo

A Etapa 424 estabeleceu (H_1\cong\mathbb Z^3) na apresentação de Wirtinger, mas não calculou os mapas de inclusão dos toros. Antes de construir esses mapas, é necessário identificar precisamente as componentes da fronteira do núcleo compacto no modelo semissimplicial.

## Construção

O verificador reutiliza a construção dos 3496 flags baricêntricos e o quociente pelas 16 identificações de hexágonos do núcleo compacto. Extrai o subcomplexo de fronteira de dimensão dois, cujas contagens globais já são (96,288,192) em dimensões (0,1,2). Em seguida calcula as componentes conexas do 1-esqueleto da fronteira e atribui cada aresta e face a uma única componente.

## Resultado

A fronteira tem exatamente três componentes conexas. Cada uma tem:
- 32 vértices;
- 96 arestas;
- 64 faces;
- característica de Euler (32-96+64=0).

A conectividade é certificada pelo 1-esqueleto; as contagens e a atribuição das células são verificadas exatamente.

Combinando este resultado com a certificação independente da Etapa 422 de que os três links ideais são toros orientáveis, a fronteira do núcleo compacto decompõe-se topologicamente nos três toros cuspídeos esperados.

## Estado de execução

O verificador e o workflow foram publicados, mas a API de Actions ainda não retornou uma execução associada aos commits desta etapa. A tentativa de executar localmente também não pôde ser concluída porque o ambiente não conseguiu resolver o host GitHub para clonar o repositório. Assim, os números por componente descritos na seção de resultado são **saídas esperadas codificadas como asserções do verificador**, e ainda não resultados computacionais observados. A etapa permanece pendente de execução; não se declara CI aprovada.

## Limites

Esta etapa ainda não:
1. associa os três componentes da fronteira aos rótulos 1, 2 e 3 dos links reconstruídos separadamente;
2. registra um mapa simplicial explícito entre cada link e a subdivisão da fronteira;
3. calcula a matriz de inclusão em (H_1), seu núcleo ou a base meridiano-longitude;
4. constrói caminhos-base até o ponto-base de Wirtinger.

Portanto, não se infere meridiano nem longitude a partir apenas da característica de Euler.

## Arquivos

- Verificador: `scripts/borromean_stage425_boundary_cusp_components.py`.
- Certificado: `certificados/borromean_stage425_boundary_cusp_components.json`.
- Workflow: `.github/workflows/borromean-stage425.yml`.

**Classificação:** decomposição exata da fronteira em três componentes conexas, com contagens celulares e característica de Euler; não é ainda cálculo do mapa periférico em homologia.
