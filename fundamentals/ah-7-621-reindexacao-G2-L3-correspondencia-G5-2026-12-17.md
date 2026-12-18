# AH.7.621 — reindexação residual em G2 para L=3 e correspondência com G5

**Data:** 17/12/2026  
**Fonte primária:** Carmi–Cohen, arXiv:2606.22410v1, §5.6 (G2), linhas 2167–2200, e (G5)–(G6), linhas 2219–2224.

## 1. Objetivo

Refinar a conclusão AH.7.620 no caso mínimo (L=3): verificar se o vetor de sinais de G2 pode ser identificado exatamente, por uma permutação de coordenadas, com os estados emparelhados (Z^+) ou (Z^-) de G5.

A distinção entre permutação abstrata de coordenadas e identificação geométrica de crossings é mantida.

## 2. Dados de G2 para L=3

A redução extrema remove dois crossings distintos, deixando (L-2=1) crossing residual de sinal (s). A inserção de um par R2 de sinais ((s,-s)) restaura três coordenadas. Após reindexação, a fonte escreve
[
Z_s^{ne}=(s,s,-s).
]

Logo:
- para (s=+): (Z_+^{ne}=(+,+,-));
- para (s=-): (Z_-^{ne}=(-,-,+)).

O crossing que já existia após a redução tem sinal (s); os dois crossings introduzidos pelo R2 têm sinais opostos (s) e (-s). Assim, no multiconjunto de três sinais há dois (s) e um (-s).

## 3. Forma do emparelhamento G5 para L=3

G5 fixa um padrão de emparelhamento R2 no bloco residual. Para (L=3), há exatamente um par e um crossing não emparelhado. Denote o par fixado por (P=\{p_1,p_2\}) e o singleton por (p_3).

Pela definição textual de G5:
- os dois crossings de (P) têm sinais opostos;
- o singleton tem sinal positivo em (Z^+) e negativo em (Z^-).

## 4. Lema combinatório

**Lema.** Para (L=3), existe uma permutação das três coordenadas que leva (Z_+^{ne}) a um estado (Z^+) de G5 e leva (Z_-^{ne}) a um estado (Z^-) de G5, preservando o padrão abstrato de um par oposto e um singleton.

**Prova.**
Seja (P=\{p_1,p_2\}) o par fixado por G5 e (p_3) o singleton. Para (s=+), atribua:
[
p_1\mapsto +,qquad p_2\mapsto -,qquad p_3\mapsto +.
]
Isso produz um par de sinais opostos e singleton positivo, isto é, o padrão de (Z^+). O vetor G2 contém exatamente dois positivos e um negativo, portanto existe uma bijeção entre suas três coordenadas e essas três posições.

Para (s=-), atribua:
[
p_1\mapsto -,qquad p_2\mapsto +,qquad p_3\mapsto -.
]
Isso produz um par oposto e singleton negativo, o padrão de (Z^-). O vetor G2 contém exatamente dois negativos e um positivo, de modo que também existe uma bijeção. (square)

Portanto, a compatibilidade de AH.7.620 no caso (L=3) pode ser fortalecida: não é apenas igualdade das contagens; existe uma permutação abstrata das três coordenadas que identifica os padrões de sinais de G2 com os estados G5 correspondentes.

## 5. O que o lema não demonstra

A permutação acima é uma bijeção de conjuntos de coordenadas de um cubo booleano. Ela não prova, por si só, que:
1. os dois crossings criados pelo R2 de G2 são precisamente os dois crossings do par geométrico fixado em G5;
2. a posição do crossing residual antigo é precisamente o singleton geométrico de G5;
3. a permutação abstrata corresponde a uma isotopia do twist que preserve os extremos, a orientação e a fronteira do disco de plantio;
4. a sombra planar marcada após a inserção coincide com a sombra de referência usada em G5.

Para estabelecer esses itens, seria necessário comparar os IDs/posições dos crossings ao longo do twist e os discos de suporte dos movimentos R2. A fonte fornece a afirmação “after reindexing the residual coordinates”, mas não foi extraída até aqui uma bijeção geométrica independente.

## 6. Contraste com L≥5 ímpar

Para (L\geq5), G2 produz (L-1) sinais (s) e um sinal (-s), com diferença de contagens (L-2\geq3). Em G5, os ((L-1)/2) pares opostos se cancelam em contagem e resta um singleton; a diferença absoluta é 1.

Uma permutação de coordenadas preserva as contagens de sinais. Portanto, para todo (L\geq5) ímpar, nenhuma permutação pode identificar (Z_s^{ne}) com (Z^+) ou (Z^-) de G5.

## 7. Veredito refinado

- **Demonstrado combinatoriamente para L=3:** existe uma permutação de coordenadas que leva o vetor G2 ao padrão de sinais de G5 com um par oposto e um singleton de sinal (s).
- **Não demonstrado geometricamente para L=3:** não sabemos se a permutação identifica o par R2 efetivamente inserido com o par fixo desenhado em G5, nem se o singleton é o crossing residual antigo.
- **Impossível por contagem para L≥5 ímpar:** a palavra G2 não pode ser uma reindexação de (Z^+) ou (Z^-) de G5.
- **G2:** continua não homologada e não refutada. O caso (L=3) ganhou uma compatibilidade combinatória exata, mas ainda não uma certificação da sombra marcada.

## 8. Próxima etapa

Inspecionar a figura do emparelhamento G5 e comparar a ordem espacial dos pares no twist com o estágio `omega_4 → omega_5) de G2. O objetivo é decidir se a permutação combinatória do caso (L=3) pode ser realizada pela identificação geométrica dos crossings, sem pressupor que toda permutação de coordenadas é induzida por isotopia.
