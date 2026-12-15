# Etapa 114 — CobComplex: resoluções dos cruzamentos e ordenação dos extremos — 14/12/2026

## 1. Objetivo

Examinar como as palavras de Morse são convertidas em complexos de Bar-Natan e identificar que informação topológica dos extremos permanece acessível. Fonte: repositório \`cbz20/khtpp\`, commit \`a8be0afe9d8e80396449eeb891930b62f47a0cf8\`.

## 2. Construção do complexo

Em \`sources/modules/Tangles.cpp\`, o método template \`Tangle::CobComplex\` percorre os slices da apresentação de Morse. Para cada posição \(i\), usa o número de extremos superiores \`top\` como deslocamento:
\[
i_{\mathrm{complex}}=i+\mathrm{top}.
\]
Assim, o índice local da palavra de Morse é convertido em índice dos extremos do objeto de dois lados.

As regras encontradas são:
- \`x_i\): chama \`cx.AddCrossing(i+top, sign, 1)\`;
- \`y_i\): chama \`cx.AddCrossing(i+top, sign, 0)\`;
- \`u_i\): chama \`cx.AddCup(i+top)\`;
- \`l_i,r_i\): chamam \`cx.AddCap(i+top)\`.

O sinal é determinado a partir das orientações no corte \`cuts[k]\`:
- para \(x_i\), orientações opostas dão sinal positivo; iguais, negativo;
- para \(y_i\), orientações iguais dão sinal positivo; opostas, negativo.

Depois de cada slice, o código verifica \`cx.check()\` e executa \`cx.cancel()\`.

## 3. Duas resoluções em AddCrossing

Em \`sources/modules/Complex.cpp\`, \`Complex<CobObj,CobMor,Coeff>::AddCrossing(i,sign,XorY)\` cria uma cópia do complexo e aplica:
\[
\texttt{AddCup}(i)\quad\text{seguido de}\quad\texttt{AddCap}(i).
\]
A rotina concatena os objetos da cópia modificada e os objetos originais, ajusta gradings, combina os blocos diagonais dos diferenciais e acrescenta mapas de cobordismo entre as duas famílias.

Isso confirma que cada cruzamento é representado por duas resoluções e mapas entre elas. A escolha entre as duas famílias depende do tipo \(x/y\); os gradings dependem do sinal. Logo, um único pareamento \`Arcs\` não representa o cruzamento inteiro: ele representa cada objeto crossingless que aparece em uma resolução.

## 4. Ordenação dos extremos de objetos de dois lados

Em \`sources/headers/Cob.h\`, o tipo \`TE\` é documentado com a seguinte convenção: os extremos são enumerados começando pelos superiores, da esquerda para a direita, e depois pelos inferiores, da esquerda para a direita.

A classe \`CobObj\` guarda:
- \`strands\`: número de fios/pares no objeto;
- \`top\`: número de extremos superiores;
- \`index\`: índice do pareamento na tabela pré-computada \`PCA::gens\);
- gradings homológico e quântico.

O método \`CobObj::arcs()\` retorna o pareamento correspondente. O construtor que recebe \`Arcs\` aplica \`arcs.rotate(top)\` antes de localizar o pareamento na tabela canônica. A documentação de \`Arcs::rotate\` diz que essa conversão gira os primeiros extremos por 180 graus para passar entre convenções de tangle unilateral e bilateral.

**Cuidado:** esta rotação de 180 graus é uma convenção de representação interna. Não é a rotação espacial de \(\pi/2\) do fator \(T_{4_1}\) em KWZ24, §7.8.

## 5. O que se pode reconstruir — e o que ainda falta

O código fornece uma trilha computacional clara:
1. a palavra de Morse determina os slices;
2. os cortes determinam orientações e sinais;
3. cada cruzamento produz duas resoluções;
4. caps e cups alteram os objetos crossingless;
5. os objetos armazenam pareamentos entre extremos ordenados.

Isso é suficiente para reconstruir, em princípio, os pareamentos de cada gerador do complexo, desde que a execução completa do complexo e a identificação dos índices sejam reproduzidas.

Ainda não fornece, por si só:
- a identificação dos quatro pontos da fronteira de Conway;
- a escolha do puncture especial;
- os dois arcos parametrizadores;
- a identificação de qual lado da apresentação corresponde a cada componente da esfera de Conway;
- o mapa de colagem/rotação usado em KWZ24, §7.8.

O complexo contém dados de resoluções e cobordismos; a marcação da esfera de Conway é um dado topológico adicional, não recuperado apenas da lista de pareamentos.

## 6. Próxima tarefa técnica

Implementar uma reprodução independente, por resolução, dos objetos \`CobObj\` para as palavras do atlas:
- gerar os dois pareamentos de cada cruzamento;
- propagar os pareamentos por caps e cups;
- manter a ordem global dos extremos (superiores e inferiores);
- comparar os pareamentos calculados com os objetos efetivamente produzidos pelo kht++.

Só depois dessa validação será razoável procurar uma correspondência entre os quatro extremos externos e a marcação de Conway. Não se deve inferir uma matriz de slopes a partir de um pareamento isolado.

## 7. Classificação

- **Confirmado pelo código:** construção de duas resoluções por cruzamento e mapas entre elas.
- **Confirmado pelo código:** deslocamento de índices locais pelo número de extremos superiores.
- **Confirmado pelo código:** ordem global dos extremos de objetos de dois lados.
- **Distinção essencial:** \`Arcs::rotate(top)\) é uma conversão interna por meia-volta, não a rotação de \(90^\circ\) de KWZ24.
- **Não determinado:** marcação da Conway sphere e matriz efetiva da rotação.
- **Sem alegação de novidade.**

## 8. Referências

Repositório \`cbz20/khtpp\`, commit \`a8be0afe9d8e80396449eeb891930b62f47a0cf8\`:
- \`sources/modules/Tangles.cpp\`: \`Tangle::CobComplex\`.
- \`sources/modules/Complex.cpp\`: \`Complex<CobObj,CobMor,Coeff>::AddCrossing\`, \`AddCap\), \`AddCup\).
- \`sources/headers/Cob.h\`: tipo \`TE\`, classes \`Arcs\) e \`CobObj\`.
- \`sources/modules/Cob.cpp\`: construtores de \`CobObj\`, \`CobObj::arcs()\` e operações de cap/cup.
