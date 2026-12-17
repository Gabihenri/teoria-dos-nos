# Etapa 583-CZ.3-AH.7.349 — reescrita canônica de Reidemeister I

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** AH.7.348.

## 1. Objetivo e limite

Implementar uma primeira transformação diagramática elementar sobre mapas combinatórios. Nesta etapa tratamos apenas um patch canônico de Reidemeister I: círculo simples sem cruzamento e a mesma curva com uma torção isolada. Não implementamos reconhecimento geral de movimentos locais em diagramas arbitrários.

## 2. Dois mapas

**Círculo sem cruzamento:** um vértice 2-valente, uma aresta em laço, um componente de projeção e um componente de fio:
[
V=1,\quad E=1,\quad F=2,\quad V-E+F=2.
]

**Patch com kink:** um vértice 4-valente, duas arestas em laço, passagem por pares opostos e uma escolha sobre/baixo:
[
V=1,\quad E=2,\quad F=3,\quad V-E+F=2.
]

A reescrita `add_r1_kink` leva o primeiro mapa ao segundo; `remove_r1_kink` executa a inversa. O teste exige igualdade estrutural exata após a ida e volta.

## 3. Quantidades verificadas

A inserção altera o número de cruzamentos de 0 para 1, mas preserva:
- conectividade do grafo de projeção;
- número de componentes fechadas de fio (um);
- característica de Euler da esfera.

A decoração de sobre/baixo é validada como uma das duas passagens opostas do cruzamento.

## 4. Resultado

**Certificado computacional:** no patch canônico codificado, R1 e sua inversa são operações bem definidas, ambas produzem mapas planos válidos, e a composição restaura exatamente o mapa inicial.

**Interpretação topológica:** o patch é o kink padrão de Reidemeister I, que representa a mesma classe de isotopia do círculo sem cruzamento. A equivalência topológica decorre do movimento de Reidemeister I conhecido; o programa verifica a consistência combinatória da codificação e da reescrita específica.

## 5. O que não foi feito

- Não há detector de R1 em diagramas arbitrários.
- Não há implementação de R2 ou R3.
- Não há prova computacional de equivalência de diagramas gerais.
- Nenhuma transformação foi definida dos conjuntos (B_i) da trilha AH para mapas de diagramas.
- Não se deduz invariante de nó dos rótulos AH.

## 6. Arquivos

- `scripts/verify_stage583cz3ah7_349_reidemeister_i_rewrite.py`
- `scripts/tests/test_stage583cz3ah7_349_reidemeister_i_rewrite.py`
- `.github/workflows/verify-stage583cz3ah7-349.yml`

**Homologação CI:** execuções 50041536879 e 50041542724 concluídas com sucesso; job `reidemeister-i` aprovado em ambas. Homologação computacional restrita ao patch canônico e aos testes descritos; não é um reconhecedor geral de R1.
