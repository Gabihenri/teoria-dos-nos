# Etapa 111 — Rastreador dos cortes nas palavras do atlas — 14/12/2026

## 1. Objetivo e escopo

Implementar um rastreador independente da apresentação de Morse kht++ para acompanhar, em cada corte horizontal:
- a ordem dos fios;
- a identidade simbólica transportada por cada posição;
- a orientação \(0=\downarrow\), \(1=\uparrow\);
- as inserções por \(l_i,r_i\);
- as remoções por \(u_i\).

O rastreador não tenta, nesta etapa, identificar os quatro pontos da Conway sphere nem atribuir uma matriz de \(PSL(2,\mathbb Z)\). Ele reconstrói a evolução combinatória dos cortes e fornece uma base auditável para essa etapa posterior.

## 2. Regras do algoritmo

Estado: lista ordenada de pares (rótulo, orientação), inicializada pelos extremos superiores \(T_0,T_1\) e pela orientação superior do atlas.

Para cada slice \(c_i\):
- \(x_i,y_i\): trocar as posições \(i\) e \(i+1\), tanto nos rótulos quanto nas orientações;
- \(l_i\): inserir antes da posição \(i\) dois novos rótulos \(C_ka,C_kb\), com orientações \((0,1)\);
- \(r_i\): inserir antes da posição \(i\) dois novos rótulos \(C_ka,C_kb\), com orientações \((1,0)\);
- \(u_i\): verificar que as duas orientações são diferentes e remover as posições \(i,i+1\).

As regras reproduzem literalmente a atualização de \`cuts\` em \`Tangles.cpp\`: cruzamentos trocam as orientações, caps inserem \((0,1)\) ou \((1,0)\), cups removem duas entradas após compatibilidade. O rótulo acompanha a mesma permutação/edição de posições.

## 3. Entrada \(T_{4_1}\)

Palavra do atlas:
\[
r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0
\]
Orientação superior: \((1,0)\).

| Slice | Operação | Corte resultante (rótulo:orientação) |
|---|---|---|
| inicial | — | \(T_0:1,\ T_1:0\) |
| r1 | inserir \(C_{0a},C_{0b}\) | \(T_0:1,C_{0a}:1,C_{0b}:0,T_1:0\) |
| y0 | trocar 0,1 | \(C_{0a}:1,T_0:1,C_{0b}:0,T_1:0\) |
| y2 | trocar 2,3 | \(C_{0a}:1,T_0:1,T_1:0,C_{0b}:0\) |
| l4 | inserir \(C_{1a},C_{1b}\) | \(C_{0a}:1,T_0:1,T_1:0,C_{0b}:0,C_{1a}:0,C_{1b}:1\) |
| y3 | trocar 3,4 | \(C_{0a}:1,T_0:1,T_1:0,C_{1a}:0,C_{0b}:0,C_{1b}:1\) |
| y3 | trocar 3,4 | \(C_{0a}:1,T_0:1,T_1:0,C_{0b}:0,C_{1a}:0,C_{1b}:1\) |
| y2 | trocar 2,3 | \(C_{0a}:1,T_0:1,C_{0b}:0,T_1:0,C_{1a}:0,C_{1b}:1\) |
| y2 | trocar 2,3 | \(C_{0a}:1,T_0:1,T_1:0,C_{0b}:0,C_{1a}:0,C_{1b}:1\) |
| y2 | trocar 2,3 | \(C_{0a}:1,T_0:1,C_{0b}:0,T_1:0,C_{1a}:0,C_{1b}:1\) |
| u1 | remover posições 1,2 | \(C_{0a}:1,T_1:0,C_{1a}:0,C_{1b}:1\) |
| y1 | trocar 1,2 | \(C_{0a}:1,C_{1a}:0,T_1:0,C_{1b}:1\) |
| y1 | trocar 1,2 | \(C_{0a}:1,T_1:0,C_{1a}:0,C_{1b}:1\) |
| u0 | remover posições 0,1 | \(C_{1a}:0,C_{1b}:1\) |

Resultado: largura final \(2\), corte final \((C_{1a}:0,C_{1b}:1)\). Os dois cups encontrados recebem pares de orientação \((1,0)\), portanto passam na verificação.

## 4. Entrada \(T_b\)

Palavra do atlas:
\[
l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2
\]
Orientação superior: \((1,1)\).

| Slice | Operação | Corte resultante (rótulo:orientação) |
|---|---|---|
| inicial | — | \(T_0:1,T_1:1\) |
| l1 | inserir \(C_{0a},C_{0b}\) | \(T_0:1,C_{0a}:0,C_{0b}:1,T_1:1\) |
| r3 | inserir \(C_{1a},C_{1b}\) | \(T_0:1,C_{0a}:0,C_{0b}:1,C_{1a}:1,C_{1b}:0,T_1:1\) |
| y2 | trocar 2,3 | \(T_0:1,C_{0a}:0,C_{1a}:1,C_{0b}:1,C_{1b}:0,T_1:1\) |
| x0 | trocar 0,1 | \(C_{0a}:0,T_0:1,C_{1a}:1,C_{0b}:1,C_{1b}:0,T_1:1\) |
| y2 | trocar 2,3 | \(C_{0a}:0,T_0:1,C_{0b}:1,C_{1a}:1,C_{1b}:0,T_1:1\) |
| y1 | trocar 1,2 | \(C_{0a}:0,C_{0b}:1,T_0:1,C_{1a}:1,C_{1b}:0,T_1:1\) |
| y1 | trocar 1,2 | \(C_{0a}:0,T_0:1,C_{0b}:1,C_{1a}:1,C_{1b}:0,T_1:1\) |
| y1 | trocar 1,2 | \(C_{0a}:0,C_{0b}:1,T_0:1,C_{1a}:1,C_{1b}:0,T_1:1\) |
| y2 | trocar 2,3 | \(C_{0a}:0,C_{0b}:1,C_{1a}:1,T_0:1,C_{1b}:0,T_1:1\) |
| y2 | trocar 2,3 | \(C_{0a}:0,C_{0b}:1,T_0:1,C_{1a}:1,C_{1b}:0,T_1:1\) |
| x0 | trocar 0,1 | \(C_{0b}:1,C_{0a}:0,T_0:1,C_{1a}:1,C_{1b}:0,T_1:1\) |
| u1 | remover posições 1,2 | \(C_{0b}:1,C_{1a}:1,C_{1b}:0,T_1:1\) |
| l2 | inserir \(C_{2a},C_{2b}\) | \(C_{0b}:1,C_{1a}:1,C_{2a}:0,C_{2b}:1,C_{1b}:0,T_1:1\) |
| x1 | trocar 1,2 | \(C_{0b}:1,C_{2a}:0,C_{1a}:1,C_{2b}:1,C_{1b}:0,T_1:1\) |
| y3 | trocar 3,4 | \(C_{0b}:1,C_{2a}:0,C_{1a}:1,C_{1b}:0,C_{2b}:1,T_1:1\) |
| y3 | trocar 3,4 | \(C_{0b}:1,C_{2a}:0,C_{1a}:1,C_{2b}:1,C_{1b}:0,T_1:1\) |
| y2 | trocar 2,3 | \(C_{0b}:1,C_{2a}:0,C_{2b}:1,C_{1a}:1,C_{1b}:0,T_1:1\) |
| y2 | trocar 2,3 | \(C_{0b}:1,C_{2a}:0,C_{1a}:1,C_{2b}:1,C_{1b}:0,T_1:1\) |
| y2 | trocar 2,3 | \(C_{0b}:1,C_{2a}:0,C_{2b}:1,C_{1a}:1,C_{1b}:0,T_1:1\) |
| x1 | trocar 1,2 | \(C_{0b}:1,C_{2b}:1,C_{2a}:0,C_{1a}:1,C_{1b}:0,T_1:1\) |
| y3 | trocar 3,4 | \(C_{0b}:1,C_{2b}:1,C_{2a}:0,C_{1b}:0,C_{1a}:1,T_1:1\) |
| y3 | trocar 3,4 | \(C_{0b}:1,C_{2b}:1,C_{2a}:0,C_{1a}:1,C_{1b}:0,T_1:1\) |
| u4 | remover posições 4,5 | \(C_{0b}:1,C_{2b}:1,C_{2a}:0,C_{1a}:1\) |
| u2 | remover posições 2,3 | \(C_{0b}:1,C_{2b}:1\) |

Resultado: largura final \(2\), corte final \((C_{0b}:1,C_{2b}:1)\). Os três cups recebem, respectivamente, \((0,1)\), \((0,1)\), \((0,1)\), portanto passam na verificação.

## 5. Auditoria e limites

- As duas palavras terminam com largura \(2\), compatível com os dois extremos superiores especificados.
- Todos os cups de ambas as palavras removem pares com orientações opostas.
- \(T_{4_1}\) termina com os dois rótulos introduzidos pelo segundo cap \(l4\).
- \(T_b\) termina com \(C_{0b}\) e \(C_{2b}\), após as permutações e remoções intermediárias.
- Os rótulos \(T_i,C_{ka},C_{kb}\) são nomes de fios/cortes no algoritmo, não nomes de punctures ou endpoints da Conway sphere.
- A sequência não identifica, por si só, a marcação da fronteira do tangle nem a rotação de \(\pi/2\) de §7.8.
- Não inferimos uma matriz de slopes a partir desses dados.

## 6. Resultados classificados

- **Demonstrado por rastreamento reproduzível das regras de \`Tangles.cpp\`:** evolução de posições e orientações para as duas palavras do atlas.
- **Verificado:** largura final \(2\) e compatibilidade de orientação em todos os cups.
- **Não determinado:** identificação dos fios rastreados com os quatro punctures e arcos parametrizadores.
- **Não determinado:** mapa de fronteira e classe em \(PSL(2,\mathbb Z)\) da rotação de §7.8.
- **Sem alegação de novidade.**

## 7. Referências de implementação

- kht++, commit \`a8be0afe9d8e80396449eeb891930b62f47a0cf8\`, \`docs/Input.md\`.
- kht++, mesmo commit, \`sources/headers/Tangles.h\`, definição de \`Cut\` e \`Slice\`.
- kht++, mesmo commit, \`sources/modules/Tangles.cpp\`, construtor \`Tangle\` e atualização de \`cuts\`.
- Atlas kht++ KWZ21a, entradas \(T_{4_1}\) e \(T_b\).


## Errata — Etapa 112 (14/12/2026)

A tabela intermediária publicada nesta etapa continha estados incorretos para \(T_b\) após algumas transposições. A execução foi refeita diretamente segundo o construtor \`Tangle\` de kht++ (\`Tangles.cpp\`), com rótulos transportados junto às orientações.

Os resultados corretos dos cups são:
- \(T_{4_1}\): \(u_1\) remove \((T_0:1,R_{0b}:0)\); \(u_0\) remove \((R_{0a}:1,T_1:0)\). Estado final: \((L_{1a}:0,L_{1b}:1)\).
- \(T_b\): \(u_1\) remove \((L_{0a}:0,T_0:1)\); \(u_4\) remove \((R_{1b}:0,T_1:1)\); \(u_2\) remove \((L_{2a}:0,R_{1a}:1)\). Estado final: \((L_{0b}:1,L_{2b}:1)\).

Todos os cups são compatíveis (orientações distintas). A tabela passo a passo anterior de \(T_b\) deve ser considerada substituída pelo rastreamento corrigido da Etapa 112. A conclusão sobre largura final 2 permanece correta. Os rótulos continuam sendo fios da apresentação de Morse, não punctures da Conway sphere.
