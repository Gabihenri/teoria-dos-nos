# Etapa 427 — inclusão da fronteira no núcleo em nível de cadeias — 15/12/2026

## Objetivo

Construir uma inclusão explícita entre o subcomplexo de fronteira e o complexo semissimplicial do núcleo compacto, antes de tentar calcular a aplicação induzida em homologia.

## Construção

A fronteira e o núcleo usam os mesmos geradores: órbitas de flags baricêntricos no quociente. Portanto, em cada grau, a inclusão é uma seleção injetiva de geradores do complexo total. O verificador registra os índices dos geradores da fronteira na enumeração global e testa, sobre os inteiros, que:

1. todo face de uma célula da fronteira continua na fronteira;
2. para graus 1 e 2, vale (d_M\circ i=i\circ d_{\partial M}).

Contagens de referência: núcleo ( (128,800,1248,576) ) em graus 0 a 3; fronteira ( (96,288,192) ) em graus 0 a 2.

## Resultado computacional

O resultado só será considerado observado após a execução do workflow. O script verifica as inclusões injetivas, fechamento por faces e identidades de cadeia. Não calcula ainda a aplicação em (H_1).

## Limites

- Não calcula (H_1(\partial M;\mathbb Z)\to H_1(M;\mathbb Z)).
- Não calcula formas normais de Smith nem coordenadas integrais de ciclos no núcleo.
- Não identifica componentes combinatórias com os rótulos dos links de cúspide reconstruídos separadamente.
- Não identifica meridianos, longitudes preferenciais ou caminhos-base.

## Arquivos

- Verificador: `scripts/borromean_stage427_chain_inclusion.py`.
- Certificado: `certificados/borromean_stage427_chain_inclusion.json`.
- Workflow: `.github/workflows/borromean-stage427.yml`.

**Classificação:** inclusão explícita de complexos de cadeia com identidades verificáveis; ainda não é o mapa induzido em homologia.
