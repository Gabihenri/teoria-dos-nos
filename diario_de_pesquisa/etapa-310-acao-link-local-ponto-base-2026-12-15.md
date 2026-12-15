# Etapa 310 — Ação no link local do ponto-base — 15/12/2026

## Objetivo
Descrever a ação do estabilizador do vértice-base 0 no link combinatório desse vértice. O link local de um vértice interior de uma superfície triangulada é um ciclo; seus vértices representam germes de arestas incidentes e suas arestas representam setores triangulares.

## Construção do link
A estrela de 0 contém seis arestas:
\[
e02,e03,e20,e21,e06,e05.
\]
Os seis triângulos incidentes conectam pares consecutivos e determinam:
\[
\operatorname{Lk}(0)\cong C_6.
\]
Uma ordem cíclica obtida diretamente das incidências é:
\[
(e02,e03,e20,e21,e06,e05).
\]

## Ação do estabilizador
O estabilizador do ponto-base é \(\{0,3\}\). A identidade fixa o ciclo termo a termo. O elemento 3 induz:
\[
(e02,e03,e20,e21,e06,e05)
\mapsto
(e21,e06,e05,e02,e03,e20).
\]
Em índices do ciclo, a permutação é:
\[
(0\ 3)(1\ 4)(2\ 5),
\]
isto é, uma meia-volta (shift por 3) em \(C_6\). Ela preserva a ordem cíclica e não é uma reflexão do link. Isso é coerente com a orientação superficial preservada por todos os oito automorfismos na Etapa 299.

Nenhum germe de aresta é fixado pelo elemento 3. Portanto, distinguir qualquer um dos seis germes incidentes reduz o estabilizador ao elemento identidade. A Etapa 309 já havia verificado a mesma conclusão por estabilizadores de pares ponto–aresta; agora ela ganha a descrição local explícita como ação de meia-volta no link.

## Significado
O automorfismo residual não é uma reflexão local: é uma rotação de ordem dois ao redor do vértice, no modelo combinatório. Assim, uma marcação de um único raio/gérmen de aresta é suficiente para quebrar a simetria residual.

Mas um germe na cúspide é apenas dado local da superfície. Ele não fornece, por si só, um caminho no complemento do enlace até o ponto-base da apresentação de Wirtinger. Não identificamos esse raio com qualquer arco de Meilhan, nem a cúspide com \(m_1,m_2,m_3\).

## Auditoria e CI
Script: `scripts/borromean_semisimplicial_basepoint_link_cycle.py`.

CI [49477050441](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49477050441) success. O log foi inspecionado e confirma:
- link de 0: \(C_6\), na ordem `e02,e03,e20,e21,e06,e05`;
- estabilizador de 0: [0,3];
- ação de 3: `[3,4,5,0,1,2]`;
- meia-volta preservando a ordem cíclica;
- todos os germes distinguidos com estabilizador trivial;
- `Stage 310 cusp basepoint link cycle: PASS`.

## Limites
A conclusão é sobre o grupo combinatório \(D_8\) e a triangulação do toro da cúspide strand. Não é uma afirmação sobre isotopias ambientes, isometrias hiperbólicas, marcação periférica no complemento ou identificação com meridianos de Wirtinger.

## Próxima etapa
Etapa 311: reconstruir o sistema de incidências da fronteira da vizinhança tubular a partir das colagens tetraédricas e verificar se o germe distinguido pode ser prolongado a um caminho periférico explícito, com extremidade e transporte de basepoint. A meta é separar o dado disponível na superfície cuspídea do dado de colagem necessário para uma marcação no complemento.
