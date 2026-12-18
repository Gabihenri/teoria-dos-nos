# AH.7.669 — ciclos de fronteira ribbon de patches de crossings

**Data:** 18/12/2026  
**Branch:** main

## 1. Objetivo

Substituir a ordem de attachments declarada externamente por uma descrição calculada a partir da estrutura combinatória do tangle. A fronteira é obtida pela permutação de rotação e pelo emparelhamento dos darts dos arcos.

## 2. Construção

Criados:
- scripts/patch_boundary_cycles.py
- scripts/tests/test_patch_boundary_cycles.py

API: patch_boundary_report(tangle, selected_crossing_ids).

Para o submapa induzido pelos crossings selecionados:
- σ é a rotação cíclica positiva em cada crossing selecionado;
- α emparelha os dois darts de cada arco interno;
- cada arco que sai do submapa é truncado e recebe um dart formal de fronteira de grau um;
- nos darts formais, σ é a identidade;
- a permutação de fronteira é φ=σ∘α.

Os ciclos de φ determinam as componentes da fronteira do espessamento ribbon. Em cada ciclo, o relatório registra a sequência cíclica dos halfedges que encontram o exterior. Também registra a orientação de cada attachment em relação ao patch (inward/outward), sem confundir essa orientação de arco com a orientação do ciclo ribbon.

## 3. Critério de vizinhança disco

Para o submapa selecionado, calculamos:
\[
\chi=V-E,\qquad \chi=2c-2g-b,
\]
onde c é o número de componentes do grafo selecionado, g o gênero ribbon e b o número de ciclos de fronteira.

O relatório marca is_disk_neighborhood=True somente quando o submapa é conectado, tem gênero zero e exatamente uma componente de fronteira. Nessas condições, a superfície ribbon conexa é um disco.

Isso é um certificado de disco na superfície orientável determinada pelo sistema de rotações. Para concluir que é um disco no plano com a posição prescrita dos quatro portos, ainda é necessária a compatibilidade com o embedding planar/global e com a fronteira externa marcada. A condição não prova isotopia nem que a substituição é R1/R2/R3.

## 4. Casos verificados

Sete testes cobrem:
1. um crossing isolado, com um ciclo de fronteira e vizinhança disco;
2. seleção parcial de um tangle com dois crossings;
3. submapa com dois crossings ligados por duas arestas internas, produzindo duas componentes de fronteira (vizinhança anular), gênero zero e não disco;
4. seleção duplicada;
5. crossing inexistente;
6. tangle de entrada inválido;
7. componente fechada selecionada, sem attachments externos: suas duas fronteiras ribbon são contadas e o gênero correto é 1.

O caso fechado também evita um erro de contagem: ciclos de fronteira sem attachments externos continuam sendo fronteiras da superfície ribbon e não podem ser descartados.

O caso anular é importante: conectividade do grafo e gênero zero não bastam para concluir que o patch é um disco. É indispensável contar as componentes da fronteira.

## 5. Limites e próximo problema

A sequência calculada é a ordem de incidência da fronteira ribbon, não uma coordenada geométrica. Para substituir AH.668 com segurança, a interface ordenada deverá ser extraída do ciclo de fronteira relevante, e a operação deverá rejeitar patches com mais de um ciclo quando se exigir uma única região disco.

Ainda precisamos formalizar a relação entre a fronteira ribbon e a curva geométrica simples que delimita um disco no plano, incluindo a posição dos attachments e a compatibilidade com a fronteira marcada do tangle completo.

**Classificação:** resultado combinatório exato para o sistema de rotação fornecido; critério de disco para a superfície ribbon; realização planar e equivalência de Reidemeister continuam condicionais/abertas.


## Homologação CI

A primeira execução #66 falhou por uma expectativa incorreta no teste de orientação do attachment c; a classificação correta é outward, pois o arco parte do crossing. Após a correção, a suíte combinada foi aprovada na CI **Verify oriented tangle transcription #70**, execução `50209092376`, job `154848853713`: `Ran 90 tests in 0.030s`, `OK`.
