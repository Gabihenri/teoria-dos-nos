# Etapa 583-CX — estrutura das famílias das 26 classes exatas

**Data:** 16/12/2026  
**Estado:** verificador e CI publicados; homologação depende da auditoria do artefato.

## Pergunta

Como as 26 classes exatas se distribuem por multiplicidade, dimensão, densidade e número ciclomático? A decomposição pode ser descrita em famílias combinatórias sem confundir a multiplicidade de uma classe com o tamanho de um componente?

## Definições

Para cada representante conectado com (r) vértices-linha, (c) vértices-coluna e (e) arestas:
- (n=r+c);
- número ciclomático (eta=e-n+1);
- árvore: (eta=0);
- unicíclio: (eta=1);
- multicíclico: (etageq2).

A multiplicidade (m) da classe é o número de componentes isomorfos a esse representante. As quantidades globais são ponderadas por (m), nunca pela simples contagem dos 26 representantes.

## Plano de auditoria

O script consome o certificado 583-CW, verifica o digest de entrada, recalcula os totais ponderados de vértices-linha, vértices-coluna, vértices e arestas, e agrupa classes por multiplicidade e número ciclomático. Também quantifica a participação das quatro classes de multiplicidade um.

## Questões científicas

1. Quais famílias de multiplicidade dominam o número de componentes?
2. Quantos componentes são árvores, unicíclios e multicíclicos?
3. Qual é a participação das quatro classes gigantes no número total de vértices e arestas?
4. Como se relacionam tamanho, densidade (e/(r+c)), desequilíbrio bipartido (r-c) e número ciclomático?

## Limites

Esta etapa é uma contagem estrutural exata dos grafos bipartidos rotulados sobre F5 já classificados em 583-CU. As categorias por número ciclomático são invariantes de grafo, mas não implicam equivalência matricial geral, conjugação não linear ou equivalência geométrica do sistema de origem.
