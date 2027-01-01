# AH.7.629-C15 — invariância do grafo local de candidatos

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente após CI 53074603333 (success), no escopo finito declarado. A falha anterior por importação ausente de Path foi corrigida antes desta execução.

## Questão

O grafo local de candidatos em raios opostos depende da ordem dos registros enriquecidos ou da escala positiva escolhida para representar cada germe?

## Método

Para cada modelo finito AH.583, constrói-se o grafo de AH.628 e compara-se sua representação rotulada por (aresta, slot) sob:
1. cinco permutações determinísticas dos registros;
2. cinco reescalas racionais positivas aplicadas aos vetores de cada germe.

A comparação é exata: vértices, incidências e vizinhanças devem coincidir.

## Interpretação

A invariância sob permutação expressa independência da ordem de processamento. A invariância sob escala positiva confirma que a relação de raios opostos depende da classe de raio orientado, e não do comprimento do vetor tangente usado como representante.

## Limites

O ensaio não prova invariância sob transformações afins gerais, mudanças arbitrárias de coordenadas ou equivalência topológica. Tampouco converte arestas do grafo de candidatos em continuações topológicas demonstradas.

## Classificação

**Em verificação computacional:** invariância da representação finita sob as transformações enumeradas.  
**Em aberto:** invariância geométrica/topológica mais ampla e completude dos links locais.
