# Etapa 583-CY — orçamento da dimensão do espaço de ciclos

**Data:** 16/12/2026  
**Estado:** verificador e CI publicados; homologação depende da auditoria do artefato.

## Pergunta

Qual é a dimensão total do espaço de ciclos dos 40.709 grafos bipartidos de incidência não triviais, e como essa dimensão se distribui entre as 26 classes exatas e suas famílias de multiplicidade?

Para cada componente conexa, usa-se o número ciclomático
\\[
\\beta=e-v+1,
\\]
que coincide com a dimensão do espaço de ciclos do grafo. A contribuição de uma classe de multiplicidade (m) é (m\\beta).

## Identidade global

A soma das dimensões dos espaços de ciclos deve coincidir com a identidade de Euler para grafos:
\\[
\\sum_i \\beta_i=E-V+C,
\\]
onde (E,V,C) são os totais ponderados de arestas, vértices e componentes conexas não triviais. Esta contagem é independente da representação matricial dos coeficientes.

## Plano de auditoria

O verificador consome o artefato homologado da Etapa 583-CX, recalcula (eta=e-(r+c)+1) em cada uma das 26 classes, pondera por multiplicidade e compara:
1. a soma por classe;
2. a soma por família de multiplicidade;
3. a identidade global (E-V+C);
4. os totais de vértices, arestas e componentes já homologados.

## Limites

A dimensão do espaço de ciclos do grafo não deve ser confundida com a nulidade da matriz de coeficientes sobre F5. A etapa não estabelece equivalência matricial, conjugação não linear ou equivalência geométrica do sistema de origem.
