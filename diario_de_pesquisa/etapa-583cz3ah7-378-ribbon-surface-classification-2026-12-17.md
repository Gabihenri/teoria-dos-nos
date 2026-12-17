# Etapa 583-CZ.3-AH.7.378 — integração ribbon–CW–classificação de superfícies

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Questão

AH.7.375 converte mapas ribbon em apresentações CW explícitas; AH.7.377 valida uma apresentação CW como superfície compacta conexa e determina orientabilidade e gênero. Esta etapa conecta os dois procedimentos, sem reconstruir manualmente as células.

## Pipeline implementado

[
(D,\alpha,\sigma)
\longrightarrow
\text{discos e bandas}
\longrightarrow
\text{CW poligonal}
\longrightarrow
\text{auditoria de superfície}
\longrightarrow
(g,b,\chi,\text{orientabilidade}).
]

A função `classify_ribbon_surface(vertex_cycles, edge_pairs)`:

1. chama `ribbon_to_cw_complex` da AH.7.375;
2. entrega a apresentação resultante a `classify_surface` da AH.7.377;
3. compara a característica de Euler da saída CW com (V_{ribbon}-E_{ribbon});
4. compara o número de componentes de fronteira com os ciclos de (phi=\sigma\circ\alpha);
5. só retorna a classificação se os dois cruzamentos forem coerentes.

## Casos de referência

| Mapa ribbon | (chi=V-E) | Fronteiras | Classificação esperada |
|---|---:|---:|---|
| Uma banda entre dois vértices de valência 1 | 1 | 1 | Disco, (g=0) |
| Um vértice e uma banda loop | 0 | 2 | Anel, (g=0) |
| Um vértice e duas bandas loops com rotação (a,b,A,B) | -1 | 1 | Toro com um disco removido, (g=1) |

Os casos são exemplos de espessamentos ribbon orientáveis segundo a convenção de AH.7.373.

## Arquivos

- `scripts/verify_stage583cz3ah7_378_ribbon_surface_classification.py`
- `scripts/tests/test_stage583cz3ah7_378_ribbon_surface_classification.py`
- `.github/workflows/verify-stage583cz3ah7-378.yml`

## Testes

A suíte cobre os três tipos topológicos de referência, rejeição de partição inválida de darts, rejeição de grafo ribbon desconexo e detecção de inconsistência artificial entre os invariantes ribbon e CW.

## Estado epistemológico

**Demonstrado sob as hipóteses do modelo:** o espessamento ribbon orientável representado por discos e bandas fornece uma superfície compacta; o pipeline utiliza a apresentação celular explícita para testar a condição local de superfície e calcular a classificação. A identidade (chi=V-E) decorre da decomposição por discos e bandas.

**A verificar computacionalmente:** se a integração implementada produz os três resultados esperados e passa os testes da CI.

**Limites:** AH.7.373 modela bandas não torcidas e uma convenção orientável de espessamento. Esta etapa não classifica espessamentos de mapas ribbon não orientáveis, não prova equivalência de todas as convenções de mapas combinatórios, e não executa colagens de várias superfícies. A colagem por fronteiras diferentes ainda depende do refinamento AH.7.376. O classificador é conservador e depende da fidelidade da apresentação CW.

## Critério de homologação

A etapa será homologada apenas após sucesso do verificador e de toda a suíte na CI. Uma execução bem-sucedida confirma os exemplos finitos cobertos, não a generalidade de todos os mapas ribbon.


## Homologação computacional

- [Execução 50051180823](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50051180823) — sucesso.
- [Execução 50051208379](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50051208379) — sucesso, incluindo o diário e o índice atualizados.
- O verificador principal classificou os três exemplos: disco, anel e toro com um disco removido.
- Seis testes passaram, cobrindo os três casos, partição inválida de darts, desconexidade e verificação de consistência Euler.

**Homologação limitada:** a integração está validada para os três espessamentos ribbon orientáveis de referência e para as condições de entrada testadas. A etapa não estende a classificação a bandas torcidas nem a todos os mapas ribbon abstratos.
