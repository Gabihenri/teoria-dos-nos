# AH.7.656-C15 — classes paralelas e offsets afins exatos

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente no escopo das equações afins  
**CI:** [run 53083376903](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53083376903) — sucesso  
**Verificador:** `verificadores/ah7656_c15_exact_parallel_classes.py`

## Objetivo

AH.655 mostrou que a incidência dos hiperplanos com vértices não distingue todas as suas classes. Esta etapa examina diretamente as equações afins: agrupa os hiperplanos por direção normal não orientada e registra os offsets normalizados exatos.

## Resultados certificados

**Família transportada**
- 64 hiperplanos;
- 6 classes de direções paralelas;
- histograma dos tamanhos: `{5: 1, 7: 2, 13: 1, 15: 1, 17: 1}`;
- perfil (tamanho da classe, número de offsets distintos): `{(5,3):1, (7,5):1, (7,7):1, (13,11):1, (15,15):1, (17,15):1}`.

**Família padrão**
- 38 hiperplanos;
- 9 classes de direções paralelas;
- histograma dos tamanhos: `{2: 3, 3: 3, 5: 1, 7: 1, 11: 1}`;
- perfil (tamanho da classe, número de offsets distintos): `{(2,2):3, (3,3):3, (5,3):1, (7,7):1, (11,11):1}`.

O verificador usa aritmética racional exata, normaliza o vetor normal pelo primeiro coeficiente não nulo e ajusta o offset pela mesma escala. A CI confirmou que as classes particionam exatamente as duas famílias e que, dentro de cada direção, os offsets são distintos.

## Interpretação

Os dois arranjos têm estruturas de paralelismo diferentes: seis direções no transportado e nove no padrão. A distribuição das multiplicidades também difere. Isso fornece uma descrição afim exata que não depende da incidência com os vértices de posto quatro.

## Limites

As classes e offsets são dados das equações nas coordenadas escolhidas. Não constituem, por si, uma classificação de automorfismos combinatórios, equivalência afim entre os arranjos ou equivalência topológica global. A comparação de paralelismo deve ser integrada a incidências entre hiperplanos e aos estratos de dimensões inferiores.

## Próxima questão

Construir uma estrutura de interseção entre hiperplanos: para cada par, distinguir paralelismo, coincidência (ausente entre hiperplanos distintos), e independência linear das normais; depois incorporar a viabilidade das interseções no domínio adaptado e as incidências com a fronteira.

## Reprodutibilidade

Execução oficial no commit `e5d02129d8fd4571d3264daab340e3f2c46a2e28`; job `verify` concluído com sucesso. Resultados extraídos do log oficial.
