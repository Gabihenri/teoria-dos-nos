# Etapa 72 — Reconstrução exata dos cortes Morse de T4_1 e T_b — 14/12/2026

**Estado:** leitura direta da implementação C++ do kht++ permitiu reconstruir os cortes horizontais de T4_1 e T_b a partir das palavras Morse e das orientações superiores. O procedimento é reproduzível e evita o modelo simplificado que falhou na etapa 63.

## 1. Fonte de implementação e regras exatas

Repositório oficial do kht++: https://github.com/cbz20/khtpp

Arquivos inspecionados:
- sources/headers/Tangles.h
- sources/modules/Tangles.cpp
- docs/Input.md

Em Tangles.h, Cut é um vetor de booleanos, com 1 = para cima e 0 = para baixo. Uma Slice é um par (tipo, índice). A documentação descreve x e y como cruzamentos, l como cap à esquerda, r como cap à direita e u como cup.

O construtor Tangle::Tangle(input, top_orient, auto_correct) atualiza os cortes da seguinte maneira:
- x ou y: troca as entradas nos índices i e i+1;
- l: insere [0,1] no índice i;
- r: insere [1,0] no índice i;
- u: se as entradas i,i+1 são opostas, apaga ambas; se são iguais e auto_correct=true, reconstrói o prefixo e altera a orientação de uma fita antes de repetir.

Essa regra está no código, não é uma interpretação geométrica inferida. Os cortes são armazenados em ordem de cima para baixo.

## 2. Reconstrução de T4_1

Entrada oficial do atlas kht++:
    r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0
    ,1,0

Corte superior: C0=(1,0).

Aplicando as regras do construtor:

| Corte | Operação recém-aplicada | Vetor |
|---|---|---|
| C0 | superior | 10 |
| C1 | r1 | 1100 |
| C2 | y0 | 1100 |
| C3 | y2 | 1100 |
| C4 | l4 | 110001 |
| C5 | y3 | 110001 |
| C6 | y3 | 110001 |
| C7 | y2 | 110001 |
| C8 | y2 | 110001 |
| C9 | y2 | 110001 |
| C10 | u1 | 1001 |
| C11 | y1 | 1001 |
| C12 | y1 | 1001 |
| C13 | u0 | 01 |

Aqui, 1 significa ↑, 0 significa ↓. Os cruzamentos y0, y2, y3 e y1 trocam posições de duas entradas iguais nos cortes correspondentes, portanto não alteram o vetor de orientação. Os dois cups removem pares opostos:
- em u1, remove-se o par (1,0) na posição 1 do corte 110001;
- em u0, remove-se o par (1,0) na posição 0 do corte 1001.

O vetor final inferior é C13=(0,1). Nenhuma correção automática de orientação é necessária.

## 3. Reconstrução de T_b

Entrada oficial do atlas kht++:
    l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2
    ,1,1

Corte superior: C0=(1,1).

A sequência de cortes, calculada pela mesma regra:

| Corte | Operação recém-aplicada | Vetor |
|---|---|---|
| C0 | superior | 11 |
| C1 | l1 | 1011 |
| C2 | r3 | 101101 |
| C3 | y2 | 101101 |
| C4 | x0 | 011101 |
| C5 | y2 | 011101 |
| C6 | y1 | 011101 |
| C7 | y1 | 011101 |
| C8 | y1 | 011101 |
| C9 | y2 | 011101 |
| C10 | y2 | 011101 |
| C11 | x0 | 101101 |
| C12 | u1 | 1101 |
| C13 | l2 | 110101 |
| C14 | x1 | 101101 |
| C15 | y3 | 101011 |
| C16 | y3 | 101101 |
| C17 | y2 | 101101 |
| C18 | y2 | 101101 |
| C19 | y2 | 101101 |
| C20 | x1 | 110101 |
| C21 | y3 | 110011 |
| C22 | y3 | 110101 |
| C23 | u4 | 1101 |
| C24 | u2 | 11 |

O vetor inferior final é C24=(1,1). Todos os cups removem pares de orientações opostas. Também não é necessária correção automática.

## 4. Consequências e limites

Agora temos dados computáveis adicionais, além das orientações superiores já conhecidas:

- T4_1: corte superior 10, corte inferior 01;
- T_b: corte superior 11, corte inferior 11.

Cada corte registra a orientação das interseções com uma linha horizontal na apresentação Morse. No retângulo do diagrama, há duas extremidades superiores e duas inferiores, e os vetores finais descrevem suas orientações relativas à linha de corte.

Isso não determina ainda:
- a identificação dos punctures A3, B2, C2, C3, D2, E2, E3;
- qual puncture é o distinguido;
- a marcação meridiano/longitude na esfera quatro-pontuada;
- a isotopia enquadrada que compara o representante kht++ ao representante preferido de KWZ22;
- a matriz da rotação de pi/2 que entra na construção de T_b.

A ordem cíclica dos quatro endpoints no bordo do retângulo pode ser lida do diagrama geométrico, mas não deve ser confundida com a escolha de marcação S2_4,* até que a identificação do puncture distinguido e dos arcos de referência seja fornecida.

## 5. Próxima etapa

1. Recuperar o SVG do diagrama ou reproduzir a saída SVG executando o código oficial com a entrada exata.
2. Ler no desenho a posição dos quatro endpoints e rastrear as componentes que os conectam.
3. Sobrepor a marcação padrão de S2_4,* da Figura 13 de KWZ24, especificando o puncture distinguido.
4. Só então comparar os arcos com a marcação preferida de KWZ22 e calcular a transformação efetiva.
5. Fazer a mesma reconstrução geométrica para T_b, sem confundir a orientação dos cortes com a rotação espacial.

## 6. Fontes

- kht++, código-fonte Tangles.h: https://github.com/cbz20/khtpp/blob/main/sources/headers/Tangles.h
- kht++, implementação Tangles.cpp: https://github.com/cbz20/khtpp/blob/main/sources/modules/Tangles.cpp
- kht++, documentação de entrada: https://github.com/cbz20/khtpp/blob/main/docs/Input.md
- kht++ atlas, T4_1: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html
- kht++ atlas, T_b: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_b.html

## 7. Classificação

- Fato confirmado pelo código: operações x/y permutam duas entradas do corte; l/r inserem os pares de orientações definidos; u remove duas entradas opostas.
- Cálculo reproduzido: sequência de cortes de T4_1.
- Cálculo reproduzido: sequência de cortes de T_b.
- Fato computacional: os vetores inferiores são 01 para T4_1 e 11 para T_b.
- Não demonstrado: identificação dos punctures nomeados e da marcação S2_4,*.
- Não demonstrado: matriz efetiva da rotação da construção de T_b.

Pesquisa em andamento; sem alegação de originalidade ou prioridade. Esta etapa pertence exclusivamente ao estudo de teoria dos nós.
