# Etapa 74 — Permutações de fronteira e limite da marcação — 14/12/2026

**Objetivo:** extrair a consequência combinatória exata dos emparelhamentos obtidos na Etapa 73, sem confundir permutação de punctures com classe de isotopia ou ação em slopes.

## 1. Ordem cíclica na fronteira do retângulo

Adotamos a orientação positiva da borda do retângulo, percorrida a partir do canto superior esquerdo:
\[
(0,1,2,3)=(T_0,T_1,B_1,B_0).
\]
Os quatro endpoints são os punctures da esfera de fronteira depois da compactificação do retângulo/disco. Esta ordem é uma convenção de desenho explícita; a orientação oposta inverte a sequência.

Com essa ordem:
- o emparelhamento de T4_1 é \(H=\{\{0,1\},\{2,3\}\}\);
- o emparelhamento de T_b é \(V=\{\{0,3\},\{1,2\}\}\).

## 2. Permutações que levam H a V

Uma permutação \(\sigma\in S_4\) compatível com a mudança de emparelhamento deve satisfazer
\[
\sigma(H)=V.
\]

Enumerando as 24 permutações de \(S_4\), exatamente oito satisfazem essa condição. Na notação de uma sequência \(\sigma(0)\sigma(1)\sigma(2)\sigma(3)\), são:
\[
0312,\ 0321,\ 1203,\ 1230,\ 2103,\ 2130,\ 3012,\ 3021.
\]

Em particular, os ciclos
\[
(0\ 1\ 2\ 3)\quad\text{e}\quad(0\ 3\ 2\ 1)
\]
são possibilidades, mas não são selecionados unicamente pelos emparelhamentos. Ambos levam o emparelhamento horizontal ao vertical.

A contagem oito também é explicada pelo estabilizador de uma matching perfeita de dois pares: ele tem ordem \(2^2\cdot2!=8\). Como a ação de \(S_4\) é transitiva nas três matchings perfeitas de quatro elementos, o conjunto de soluções tem oito elementos.

## 3. O que isso prova — e o que não prova

**Prova combinatória:** se a comparação entre as apresentações for feita por uma homeomorfia da fronteira que preserve a estrutura de endpoints, sua permutação deve pertencer ao conjunto de oito possibilidades acima, sob a convenção cíclica declarada.

**Não prova:** qual das oito permutações é a rotação espacial usada na construção de T_b em KWZ24 §7.8. O emparelhamento não registra orientação espacial do eixo de rotação, posição do tangle dentro da bola, nem identificação dos punctures com os rótulos das figuras.

**Não prova:** a matriz da ação nos slopes. Mesmo uma permutação de punctures conhecida não determina em geral a classe de isotopia relativa à fronteira: o grupo de classes de mapeamento da esfera quatro-pontuada contém elementos que fixam os quatro punctures individualmente (subgrupo puro) e ainda assim agem não trivialmente em curvas essenciais/slopes. Portanto, a informação de endpoints é necessária, mas insuficiente para recuperar a ação modular.

## 4. Distinção entre três níveis

1. **Emparelhamento:** quais endpoints pertencem ao mesmo arco. Obtido na Etapa 73.
2. **Permutação de punctures:** como uma identificação da fronteira leva os quatro endpoints de uma apresentação aos quatro da outra. A Etapa 74 restringe as possibilidades a oito, mas não escolhe uma.
3. **Classe de mapeamento / ação em slopes:** inclui dados de torção (por exemplo, twists puros) que não são vistos pela permutação. Ainda não recuperada.

Essa separação impede inferir \(s\mapsto -1/s\), \(s\mapsto s+4\), ou qualquer outra transformação somente a partir do emparelhamento.

## 5. Próximo passo verificável

A próxima etapa precisa recuperar um dado geométrico que não está no código Morse abstrato:
- o diagrama de \(T_b\) e a operação de rotação efetivamente usada em §7.8, com eixo e identificação da esfera;
- a correspondência entre os quatro endpoints do retângulo kht++ e os quatro punctures nomeados na figura do artigo;
- a identificação dos arcos de referência (meridiano/longitude ou os arcos tracejados da parametrização padrão).

A partir desses dados, será possível escolher uma das oito permutações e, após fixar a marcação completa, determinar se há twist puro adicional.

## 6. Classificação

- **Demonstrado por enumeração:** há exatamente oito permutações de quatro punctures que levam o emparelhamento H ao V.
- **Demonstrado por convenção explicitada:** ordem cíclica do retângulo \(T_0,T_1,B_1,B_0\).
- **Não identificado:** qual permutação é realizada pela rotação de §7.8.
- **Não identificado:** a classe de mapeamento completa e sua matriz em slopes.
- **Sem alegação de novidade:** é uma restrição combinatória elementar aplicada aos dados reconstruídos, não uma descoberta sobre a classificação de tangles.

Pesquisa em andamento; esta etapa pertence exclusivamente ao estudo de teoria dos nós.
