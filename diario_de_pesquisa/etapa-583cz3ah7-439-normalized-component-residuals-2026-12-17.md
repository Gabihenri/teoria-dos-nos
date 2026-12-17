# Etapa 583-CZ.3-AH.7.439 — normalização das incidências residuais por exposição

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

A concentração de resíduos entre as componentes do suporte permanece quando se controla descritivamente pela quantidade de pares incidentes a cada aresta? A comparação muda quando cada aresta recebe o mesmo peso, em vez de agregar todas as incidências?

## Definições

Para cada aresta de suporte e:

- exposição(e): número de pares distintos com resíduo não nulo incidentes a e;
- taxa residual(e): incidências de cenários residuais atribuídas a e divididas por exposição(e);
- taxa primária(e) e taxa secundária(e): incidências dos respectivos canais divididas pela mesma exposição.

Para cada componente, calcular duas medidas distintas:
1. taxa agrupada: soma das incidências residuais dividida pela soma das exposições;
2. média por aresta: média aritmética das taxas individuais, atribuindo o mesmo peso a cada aresta.

As taxas direcionais também serão normalizadas pela exposição da componente. Nenhuma dessas razões será interpretada como probabilidade.

## Método e verificações

Reutilizar os perfis exatos AH.7.435 e as transformações de suporte/incidência AH.7.436–AH.7.437. Verificar a partição das arestas entre componentes, exposição positiva e conservação das 30 incidências atribuídas às arestas e das 16 incidências par-aresta (8 pares, duas arestas por par).

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_439_normalized_component_residuals.py`
- Testes: `scripts/tests/test_stage583cz3ah7_439_normalized_component_residuals.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-439.yml`

## Estado

CI `50085382131` concluída com sucesso: cálculo integral e testes unitários aprovados. A etapa AH.7.439 está homologada quanto à execução e às verificações de conservação. Os valores calculados devem ser lidos no artefato de saída da execução; não foram transcritos neste diário nesta atualização.

## Escopo

Diagnóstico descritivo de exposição em um grafo finito derivado de AH.421. Não é estimativa probabilística, inferência estatística, relação causal, invariante topológico ou teorema universal.
