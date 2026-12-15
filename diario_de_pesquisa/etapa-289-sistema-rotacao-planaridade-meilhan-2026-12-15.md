# Etapa 289 — Sistema de rotação e planaridade do grafo de cruzamentos — 15/12/2026

## 1. Objetivo

Passar das palavras de Gauss da Etapa 288 para o grafo 4-valente com dados locais de rotação. A construção parte exclusivamente das três palavras cíclicas over/under certificadas na etapa anterior.

## 2. Grafo subjacente

Os seis cruzamentos (C1,ldots,C6) são os vértices. Cada encontro consecutivo em uma palavra de Gauss determina uma aresta, resultando em 12 arestas:

- Componente 1: (C6-C2, C2-C1, C1-C4, C4-C6).
- Componente 2: (C4-C3, C3-C2, C2-C5, C5-C4).
- Componente 3: (C5-C1, C1-C3, C3-C6, C6-C5).

O grafo é conexo, tem seis vértices, doze arestas e grau quatro em cada vértice. Seu conjunto de arestas é o de (K_6) retirando o emparelhamento perfeito
[
{(C1,C6),(C2,C4),(C3,C5)},
]
isto é, o grafo octaédrico.

## 3. Meias-arestas e involução de arestas

Cada encontro U/O tem uma meia-aresta de entrada e uma de saída: são 24 darts. A involução (alpha) emparelha a saída de um encontro com a entrada do próximo encontro no mesmo componente. Assim, (alpha) tem 12 transposições e codifica as 12 arestas.

## 4. Enumeração dos sistemas de rotação

Em cada cruzamento de grau quatro, as duas meias-arestas da passagem inferior são opostas, assim como as duas da passagem superior. Há duas escolhas de ordem cíclica local, reversas entre si. Enumeramos todas as (2^6=64) escolhas globais.

Para cada escolha, a permutação de faces é (phi=sigma\circ\alpha), onde (sigma) é a permutação de rotação local. As órbitas de (phi) são as fronteiras das faces da imersão combinatória.

**Resultado da enumeração:**
- exatamente dois sistemas têm característica de Euler 2;
- máscaras binárias: 7 e 56;
- ambos têm 8 faces, todas triangulares;
- (V-E+F=6-12+8=2), portanto gênero orientável zero.

As duas soluções são o par de imagens especulares, obtidas pela reversão simultânea das seis rotações locais.

## 5. Interpretação

A enumeração fornece uma certificação combinatória de que o grafo de cruzamentos codificado pelas palavras de Gauss admite imersão na esfera. O grafo subjacente é o grafo octaédrico e a decomposição facial é triangular.

A contagem de Euler, isoladamente, não provaria planaridade para um grafo arbitrário; aqui ela é usada após a construção explícita do sistema de rotação e o cálculo de todas as órbitas faciais.

## 6. Limites

- As rotações locais são enumeradas a partir dos pares de ramos opostos U/O; não foram extraídas independentemente por leitura métrica da figura.
- As duas soluções espelhadas permanecem indistinguíveis sem fixar uma orientação da esfera de projeção e uma convenção geométrica compatível.
- Não atribuímos sinais de writhe.
- Não foi construída isotopia ambiente marcada entre o diagrama de Meilhan e a triangulação de Ibarra–Mathews–Purcell.
- Continua sem certificação a identificação de qualquer (m_i) com a cúspide *knot strand*.

## 7. Reprodutibilidade

Verificador: `scripts/borromean_meilhan_rotation_system.py`.

Certificado: `certificados/borromean_meilhan_rotation_system.json`.

O script foi incluído no workflow de CI.

## 8. Próxima etapa — Etapa 290

Extrair as oito faces triangulares dos dois sistemas de rotação e comparar as duas soluções por reversão global. Em seguida, fixar explicitamente uma orientação de superfície e investigar quais dados orientados do diagrama publicado eliminam a ambiguidade especular. Não usar essa escolha para inferir writhe sem derivação.

## 9. Classificação

- **Resultado:** enumeração completa dos 64 sistemas de rotação; exatamente dois são esféricos, espelhados, com oito faces triangulares.
- **Resultado estrutural:** o grafo subjacente é o grafo octaédrico.
- **Não demonstrado:** seleção geométrica entre espelhos, sinais de writhe ou isotopia marcada para a triangulação.
- **Originalidade/prioridade:** nenhuma reivindicação.
