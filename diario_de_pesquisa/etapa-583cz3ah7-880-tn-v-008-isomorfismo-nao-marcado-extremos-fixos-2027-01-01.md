# AH.7.880 — Isomorfismo não marcado do grafo topológico com seis extremos fixos

**Data:** 01/01/2027  
**Estado:** homologada como certificado negativo específico; CI inicial `53214440129` e verificação topológica corrigida `53215334528` concluídas com sucesso.  
**Escopo:** grafos planares PL completos extraídos dos traços Before/After do SVG TN-V-008, ignorando os rótulos de fios e de pares de cruzamento, mas fixando individualmente os seis extremos nomeados.

## Objetivo

A AH.879 mostrou que não há isomorfismo do grafo marcado que preserve simultaneamente rótulos A/B/C, pares AB/AC/BC e ordem orientada L→R em cada fio. A AH.880 remove deliberadamente os rótulos dos fios e dos cruzamentos para testar se a obstrução desaparece no grafo abstrato, mantendo fixos apenas os seis extremos L_A, L_B, L_C, R_A, R_B, R_C.

## Construção e busca exaustiva

O verificador `verificadores/tn_v_008_unmarked_endpoint_fixed_graph_isomorphism.py` reconstrói cada grafo a partir de todos os vértices PL e dos três cruzamentos exatos, subdividindo cada segmento nos pontos de cruzamento. A aritmética usa `fractions.Fraction`; não há tolerância numérica.

Em cada painel, o grafo tem 15 vértices e 15 arestas: seis extremos de grau 1, seis vértices de grau 2 e três cruzamentos de grau 4. Os extremos são identificados semanticamente pelo início/fim dos três traços e fixados sob o mesmo nome.

Uma vez fixados os extremos, todo isomorfismo possível deve permutar os três vértices de grau 4 e os seis vértices de grau 2. O verificador enumera exaustivamente 3! × 6! = 4320 bijeções internas, testa a preservação exata das arestas e, para cada isomorfismo abstrato candidato, testa também a compatibilidade dos sistemas de rotação locais, nos sentidos preservador e reversor de orientação.

## Resultado certificado

CI `53214440129` (success), job `verify`:
- 15 vértices e 15 arestas em Before e After;
- mesma sequência de graus: 1⁶, 2⁶, 4³;
- seis extremos fixados por seus nomes;
- 0 isomorfismos abstratos com extremos fixos entre as 4320 bijeções candidatas;
- 0 isomorfismos compatíveis com sistemas de rotação preservadores;
- 0 isomorfismos compatíveis com sistemas de rotação reversores.

**Conclusão corrigida:** nem mesmo após esquecer os rótulos A/B/C e AB/AC/BC e suprimir todos os vértices de grau 2 existe isomorfismo entre os grafos topológicos que fixe individualmente os seis extremos marcados. A obstrução da AH.879 não era apenas causada pelos rótulos de cruzamento, pelos rótulos dos fios ou pela subdivisão PL escolhida.

## Limites de interpretação

Este é um certificado negativo para um homeomorfismo planar que leve um grafo extraído do painel Before ao grafo do painel After mantendo os seis extremos identificados. Não é uma obstrução à isotopia ambiente em três dimensões: uma isotopia de tangles pode alterar a projeção ao atravessar eventos de Reidemeister, e não precisa induzir um isomorfismo entre esses dois grafos de projeção fixos.

A AH.880 não constrói uma correspondência PL global, não prova inexistência de qualquer outro modelo ou parametrização, e não estabelece isotopia relativa à fronteira para o TN-V-008. Mantêm-se as ressalvas anteriores: AH.854 não homologada; AH.855–856 limitadas aos censos e agrupamentos de eventos; AH.876 refuta apenas o mapa em leque específico de seis extremos; AH.858 é uma candidata PL separada ainda não identificada com o SVG. Wh(C15) permanece em aberto.

## Próxima pergunta matemática

Investigar se existe uma equivalência por subdivisão/expansão do grafo ou uma correspondência de complexos de cordas que permita codificar a troca de ordem dos cruzamentos sem exigir um isomorfismo entre os grafos de projeção fixos. Qualquer construção deverá preservar a informação de extremidades e distinguir explicitamente dados de projeção, dados de tangle e isotopia 3D.
