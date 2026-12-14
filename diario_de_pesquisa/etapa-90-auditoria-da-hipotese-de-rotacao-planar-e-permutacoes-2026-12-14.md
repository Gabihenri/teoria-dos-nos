# Etapa 90 — Auditoria da hipótese de rotação planar e permutações — 14/12/2026

## 1. Fonte primária relida

A seção 7.8 de KWZ24 afirma que \(T_b\) é obtido pela soma de duas cópias de \(T_{4_1}\), depois de girar uma delas por \(\pi/2\). O parágrafo não identifica explicitamente o eixo espacial, a posição dos quatro endpoints em uma seção plana, nem a correspondência entre a apresentação Morse kht++ e a esfera de quatro punctures.

A Figura 1 de KWZ24 discute outra operação: a rotação de \(T_2\) em torno de um eixo vertical na decomposição geral de uma soma de Conway tangles, usada para comparar decomposições. Não se deve identificar automaticamente essa rotação com a rotação de \(\pi/2\) da seção 7.8.

Fonte primária:
https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf/thin_links_and_conway_spheres.pdf
§7.8, p. 1518; Figura 1, p. 1469.

## 2. O erro de modelagem identificado

Na apresentação kht++, \(T_0,T_1\) são os endpoints superiores e \(B_0,B_1\) os inferiores, cada par ordenado da esquerda para a direita. Eles estão nas bordas superior e inferior do retângulo de apresentação. Não são, por definição, os quatro vértices de um quadrado.

Por isso, a aplicação de uma rotação rígida de 90 graus do quadrado de vértices \((T_0,T_1,B_1,B_0)\) à apresentação kht++ exigia uma identificação geométrica que não havia sido fornecida. A hipótese não pode ser extraída apenas da palavra Morse ou do pareamento de endpoints.

A Etapa 89 foi corrigida com uma errata: seus dois 4-ciclos são resultados de um modelo hipotético de quatro pontos dispostos nos cantos de um quadrado, e não uma conclusão sobre a rotação espacial de §7.8.

## 3. O que os pareamentos realmente permitem concluir

A reconstrução combinatória permanece válida:
\[
H=\{\{T_0,T_1\},\{B_0,B_1\}\},\qquad
V=\{\{T_0,B_0\},\{T_1,B_1\}\}.
\]
Se uma bijeção dos quatro endpoints deve levar o pareamento \(H\) ao pareamento \(V\), existem oito permutações possíveis. Essa contagem foi obtida nas Etapas 74–75 e não depende da hipótese de rotação planar.

Sem a geometria da rotação, não há fundamento para selecionar duas dessas oito permutações. Mesmo a permutação dos punctures, quando conhecida, não determina por si só a classe de mapeamento completa: o grupo puro de mapeamentos pode agir não trivialmente mantendo os punctures individualmente fixos.

## 4. Separação entre três níveis geométricos

Para resolver a questão, devem ser construídos separadamente:

1. **Apresentação Morse:** retângulo com endpoints superior/inferior e palavra de cortes kht++.
2. **Fronteira do tangle:** esfera \(S^2\) com quatro punctures, com uma identificação explícita dos endpoints da bola.
3. **Parametrização apontada Khovanov:** esfera \(S^2_{4,*}\), com os dois arcos parametrizadores e o puncture especial.

A rotação espacial atua primeiro no nível 2. A palavra Morse é uma apresentação do tangle, e não fornece automaticamente o mapa no nível 2. O cálculo de slopes ocorre no nível 3. É necessário construir os mapas de identificação entre os três níveis antes de representar a rotação por uma matriz.

## 5. Consequência para a hipótese J e para a matriz da Etapa 80

A matriz \(J\) continua sendo um automorfismo válido do toro padrão, com ação de slope \(s\mapsto-1/s\), dentro da convenção escolhida. Porém, a Etapa 89 não fornece evidência contra nem a favor de que a rotação concreta de §7.8 corresponda a \(J\): a comparação anterior misturou uma disposição hipotética dos endpoints com a apresentação Morse.

Da mesma forma, a matriz condicional \(A=\begin{pmatrix}0&1\\-1&4\end{pmatrix}\) da Etapa 80 continua sendo apenas a solução algébrica de duas correspondências hipotéticas de slopes, sem validação geométrica.

## 6. Próximo passo concreto

O alvo documental é o diagrama original de \(T_{4_1}\) e a descrição completa da operação de rotação usada para construir \(T_b\). A página do atlas KWZ21a confirma a palavra Morse e oferece um link SVG, mas o recurso SVG não ficou acessível nesta consulta. Uma reconstrução gráfica da palavra Morse pode recuperar o desenho da apresentação, mas ainda será necessário saber como o retângulo é embutido na bola e como a rotação espacial atua nessa embutida.

Não se deve promover uma matriz de slopes enquanto essa identificação não estiver estabelecida.

## 7. Classificação

- **Confirmado:** pareamentos Morse de \(T_{4_1}\) e \(T_b\).
- **Confirmado por KWZ24:** soma de duas cópias, uma girada por \(\pi/2\), §7.8.
- **Não especificado no texto consultado:** eixo e mapa explícito da rotação sobre os endpoints da apresentação kht++.
- **Errata:** os dois 4-ciclos da Etapa 89 são apenas condicionais a um modelo quadrado não identificado com a apresentação Morse.
- **Não determinado:** permutação real dos punctures, transporte dos arcos e matriz de slopes efetiva.

Nenhuma alegação de novidade.


## 8. Inspeção visual da página original de §7.8

Foi aberto o PDF integral do artigo e inspecionada a página impressa 1518 (PDF, página de índice 52). A seção 7.8 confirma textualmente: \(T_b\) é soma de duas cópias de \(T_{4_1}\), uma girada por \(\pi/2\). A página não inclui, nesse parágrafo, um desenho da operação, eixo de rotação, marcação dos quatro endpoints, nem indicação dos arcos parametrizadores. A página anterior/seguinte não deve ser usada para inferir uma identificação não desenhada.

A inspeção confirma a limitação documental: o artigo dá a construção topológica em palavras, mas a página de §7.8 não resolve a conversão entre a rotação e a apresentação Morse kht++. A tabela 2, indicada no texto, apresenta os dados dos tangles e invariantes, não substitui por si só a especificação de uma parametrização da fronteira.

Referência: PDF de KWZ24, página impressa 1518, §7.8.
