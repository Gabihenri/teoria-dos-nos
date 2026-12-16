# Etapa 583-CZ.3-K — auditoria global esparsa da correção de caminhadas

**Data:** 16/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** execução `49736824776`, job `153215823203` — sucesso  
**Artefato:** `16971015905`

## Objetivo

Aplicar a identidade da Etapa 583-CZ.3-J à lista esparsa integral da Etapa 583-CC, sem formar a matriz densa (AA^TA) e sem materializar a multiplicidade para cada par de extremos.

## Identidade agregada

O número total de caminhadas de três arestas é:

[
W_3=sum_{xin C}deg(x)sum_{yin N(x)}deg(y),
]

onde (x) percorre vértices-coluna e (y) os vértices-linha adjacentes a (x).

Para cada aresta ((r,c)), existem exatamente (deg(r)+deg(c)-1) caminhadas degeneradas que repetem um dos extremos. Portanto:

[
P_3=W_3-sum_{(r,c)in E}(deg(r)+deg(c)-1).
]

A implementação agrega as parcelas por componente com union-find. Ela usa a lista esparsa original e não executa multiplicação matricial densa.

## Resultado global

- Linhas: 1.629.156.
- Colunas: 791.676.
- Arestas: 2.984.225.
- Componentes incluindo isolados: 647.441.
- Componentes não isoladas: 40.709.
- Caminhadas de três arestas antes da correção: **228.900.048**.
- Caminhadas degeneradas removidas: **40.164.821**.
- Caminhos simples de três arestas após correção: **188.735.227**.

O total coincide exatamente com o censo independente da Etapa 583-CZ.3-C. As quatro maiores componentes também reproduzem os quatro valores de caminhos simples daquele censo: 26.626.772; 21.885.534; 21.813.013; 16.483.608.

## Integridade

- Entrada: execução `49709895701`, SHA-256 gzip `ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215`.
- ZIP de saída: SHA-256 `8f6bef1fe3ead1a59cbc9ed759fbff956d4e72ff77c90e96ac705cf99119a3ba`.
- JSON de saída: SHA-256 `7a7f8fdf626eca1333e02542f7277c48060069d8e52b46a9ac9b4ca0f5b9d54d`.
- Certificado: `certificados/borromean_stage583cz3k_global_walk_correction.json`.

## Limites

Este cálculo certifica o escalar total e sua decomposição por componente, não a matriz de multiplicidades (P_{r,c}). Não calcula pares de caminhos com disjunção interna e não fornece (C_8). A incidência considerada é não rotulada; os resultados não são, por si, invariantes de nó ou enlace.

**Conclusão:** Etapa 583-CZ.3-K homologada para a auditoria global esparsa do total de caminhos simples de comprimento três.
