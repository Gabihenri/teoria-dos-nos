# AH.7.620 — comparação combinatória entre G2 e o emparelhamento R2 de G5

**Data:** 17/12/2026  
**Fonte primária:** Carmi–Cohen, arXiv:2606.22410v1, §5.4, Definição 5.9, e §5.6, (G2), (G5)–(G6).

## 1. Pergunta

A pista identificada em AH.7.619 foi a existência, na Definição 5.9, de um padrão fixo de emparelhamento R2 de (L-1) crossings do twist residual, deixando um crossing não emparelhado. Precisamos determinar se esse é o mesmo emparelhamento que a inserção R2 de G2 usa para converter o estado excepcional.

## 2. Duas construções distintas na fonte

### 2.1 G2: uma única inserção R2

Para (s\in\{+,-\}), G2 parte de um estado residual homogêneo de comprimento (L), remove dois crossings extremos por duas sequências R3→R1 e obtém um bloco residual de comprimento (L-2), ainda homogêneo em sinal (s). Depois insere **um par R2** de sinais ((s,-s)), restaurando comprimento (L).

Após reindexação, a palavra declarada é
[
Z_s^{\mathrm{ne}}=(\underbrace{s,\ldots,s}_{L-1\text{ entradas}},-s).
]
Logo, o multiconjunto de sinais tem contagens (L-1) de (s) e (1) de (-s).

### 2.2 Definição 5.9: emparelhamento fixo de todo o bloco menos um crossing

A Definição 5.9 toma (L) crossings, com (L) ímpar, fixa um padrão R2 sobre (L-1) deles, deixando um crossing (z_*\) sem parceiro. Cada par fixo recebe sinais opostos, e o crossing não emparelhado recebe o sinal positivo ou negativo para definir (Z^+) e (Z^-).

Assim, se (L=2m+1), existem (m) pares, cada qual contendo um sinal (+) e um sinal (-), mais um crossing isolado. As contagens totais são necessariamente:
- (m+1) sinais (+) e (m) sinais (-), ou
- (m) sinais (+) e (m+1) sinais (-).

A diferença absoluta entre as contagens é, portanto, exatamente (1).

## 3. Comparação combinatória

Para o estado G2, a diferença absoluta entre as contagens é
[
|(L-1)-1|=L-2.
]
Para um estado da face residual da Definição 5.9, a diferença é (1).

Portanto:
- se (L=3), as duas contagens podem coincidir: G2 tem dois sinais (s) e um sinal (-s), que podem ser organizados como um par oposto mais um crossing isolado;
- se (L\geq5) é ímpar, (L-2\geq3), de modo que (Z_s^{\mathrm{ne}}) **não pode** ser um dos estados (Z^+,Z^-) da Definição 5.9 para qualquer emparelhamento completo de (L-1) coordenadas em pares de sinais opostos.

Esse é um resultado puramente combinatório; independe da leitura dos desenhos.

## 4. Consequência para a hipótese de identificação

A pista G5 não fornece, em geral, a identificação procurada para G2. Os dois procedimentos usam pares R2, mas seus papéis e padrões de sinais são diferentes:
- G2 insere um único par cancelável ((s,-s)) no bloco reduzido;
- Definição 5.9 fixa ((L-1)/2) pares canceláveis distribuídos pelo bloco inteiro, deixando um único crossing efetivo.

Para (L=3), há compatibilidade possível no nível da contagem: o único par da Definição 5.9 poderia coincidir com o par inserido em G2, deixando o terceiro crossing como efetivo. Mas essa possibilidade não determina qual coordenada é o singleton, quais são as duas coordenadas emparelhadas, nem prova que o par desenhado em G2 é o mesmo par R2 do padrão fixo.

Para (L\geq5), a identificação direta de (Z_s^{\mathrm{ne}}) com (Z^\pm) é impossível pela contagem de sinais. Isso não contradiz G2: mostra apenas que G2 não pode ser justificada identificando seu estado final com a face especial de G5.

## 5. Distinção adicional: diagrama versus sombra fixa

A fonte define a sombra (S) esquecendo over/under e define (Q(S)=\{\pm1\}^{\operatorname{cross}(S)}). Uma operação R2 altera localmente a projeção e introduz dois vértices de crossing. Para chamar o resultado de um vértice do cubo de uma sombra fixa, deve-se fornecer uma identificação entre os crossings do diagrama após a isotopia e as coordenadas de (\operatorname{cross}(S)), ou explicitar a sombra de referência apropriada.

A contagem (L-2+2=L) preserva o número de crossings, mas não prova, por si só, que a sombra resultante é a mesma sombra marcada nem que as posições podem ser reindexadas como coordenadas preexistentes. A frase “after reindexing the residual coordinates” é a afirmação da fonte; a auditoria independente ainda não reconstruiu essa bijeção de coordenadas.

## 6. Veredito

**Resultado demonstrado:** para (L\geq5) ímpar, o estado (Z_s^{\mathrm{ne}}) de G2 não pertence à classe de estados (Z^\pm) da Definição 5.9, pois suas contagens de sinais não podem ser produzidas por pares opostos mais um singleton. Para (L=3), há compatibilidade combinatória, mas não identificação geométrica independente.

**Correção de hipótese:** o emparelhamento R2 de G5 não é uma explicação geral da inserção R2 de G2. Deve ser tratado como uma construção distinta, exceto pela coincidência possível no caso mínimo (L=3).

**Estado de G2:** coerência textual e de contagem preservada; correspondência com a sombra fixa e certificação geométrica continuam pendentes. G2 não homologada e não refutada.

## 7. Próximo passo

Auditar a expressão “after reindexing the residual coordinates” em G2: determinar quais conjuntos de crossings são identificados antes e depois da inserção, e se a fonte fornece uma bijeção de coordenadas que preserve a sombra. Em paralelo, registrar que a face residual de G5 não pode servir como identificação geral para (L\geq5).
