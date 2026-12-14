# Etapa 89 — Restrição da permutação de endpoints pela rotação do retângulo — 14/12/2026

## 1. Dados combinatórios de partida

A reconstrução das Etapas 72–75, confirmada pelos dados de entrada do atlas KWZ21a, fornece as seguintes parelhas de endpoints na apresentação retangular:

- \(T_{4_1}\): \(\{T_0,T_1\}\) e \(\{B_0,B_1\}\), isto é, pareamento horizontal;
- \(T_b\): \(\{T_0,B_0\}\) e \(\{T_1,B_1\}\), isto é, pareamento vertical.

Aqui \(T_i\) são os endpoints superiores, \(B_i\) os inferiores, sempre numerados da esquerda para a direita. Isso é conectividade de arcos, não ainda uma identificação marcada com os punctures de \(S^2_4\).

## 2. Restrição adicional: rotação planar preserva a ordem cíclica

Considere o retângulo padrão, com os quatro cantos na ordem cíclica
\[
(T_0,T_1,B_1,B_0).
\]
Uma rotação planar de quarto de volta é orientação-preservadora e induz uma das duas permutações cíclicas de passo um:
\[
\rho_+=(T_0\ T_1\ B_1\ B_0),\qquad
\rho_-=(T_0\ B_0\ B_1\ T_1).
\]
Aplicando qualquer uma delas ao pareamento horizontal:
\[
H=\{\{T_0,T_1\},\{B_0,B_1\}\},
\]
obtemos o pareamento vertical:
\[
V=\{\{T_0,B_0\},\{T_1,B_1\}\}.
\]
Portanto, **se** a rotação geométrica de §7.8 é representada na apresentação retangular por uma rotação planar rígida do quadrado/retângulo, e não por uma reflexão ou por outra isotopia de fronteira, então a permutação de endpoints fica reduzida a exatamente duas possibilidades: os dois sentidos de quarto de volta.

Isso melhora a análise anterior: entre as oito permutações de \(S_4\) compatíveis apenas com os pareamentos (Etapas 74–75), a hipótese de rotação planar preservadora da orientação deixa apenas duas.

## 3. Consequência para o puncture especial

As duas permutações acima são 4-ciclos: nenhuma fixa individualmente um dos quatro endpoints. Assim, sob a hipótese de que o endpoint especial acompanha um dos quatro endpoints retangulares, a rotação o transporta para outro puncture. Nesse cenário, a rotação não pertence ao estabilizador do puncture especial \(\operatorname{Mod}(S^2_{4,*})\) no chart original de slopes.

Isso não contradiz o Teorema 5.2 de KWZ24, que formula equivariância para \(\operatorname{Mod}(S^2_4)\). Significa apenas que, para expressar o resultado no chart apontado de §5.3, precisamos transportar o puncture especial e especificar a reidentificação que o leva de volta ao puncture padrão.

## 4. Comparação com o candidato toroidal J

No chart toroidal padrão da Etapa 85, a matriz
\[
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}
\]
atua nos quatro pontos de 2-torção com uma transposição e dois pontos fixos (na convenção então escolhida). Ela não induz um 4-ciclo nessa marcação.

Logo, a identificação direta entre \(J\) e a rotação planar dos quatro cantos do retângulo não é compatível com as duas ações de punctures descritas acima. Para relacioná-las seria necessário explicitar outra identificação entre os quatro endpoints retangulares e os quatro pontos de ramificação, ou outro levantamento afim/basis chart. Não é permitido simplesmente declarar que ambas são “quarto de volta”.

## 5. O que está provado e o que permanece condicional

- **Combinatório confirmado:** pareamento horizontal para \(T_{4_1}\) e vertical para \(T_b\).
- **Dedução condicional rigorosa:** se a operação de §7.8 corresponde a rotação planar rígida do retângulo, sua permutação nos quatro endpoints é uma das duas 4-ciclos acima.
- **Consequência condicional:** o endpoint distinguido é movido, portanto a ação não é diretamente apontada no chart original.
- **Não determinado:** se a rotação espacial de §7.8 induz exatamente essa rotação planar da apresentação kht++; o artigo não explicita no texto a identificação entre o eixo de rotação e o retângulo da palavra Morse.
- **Não determinado:** matriz de slope após reidentificação apontada.

A hipótese \(J\) não é promovida a resultado. A incompatibilidade de permutações mostra que a identificação direta anteriormente sugerida é insuficiente.

## 6. Próximo passo

Recuperar a imagem do diagrama de entrada de \(T_{4_1}\) e de \(T_b\) e comparar a posição do eixo de rotação de §7.8 com o retângulo de apresentação kht++. Se a rotação espacial não for a rotação planar rígida assumida aqui, a restrição a duas permutações não se aplica. Se for, o puncture especial é transportado e será necessário compor com uma reidentificação apontada antes de calcular slopes.

Nenhuma alegação de novidade.


## Errata — Etapa 90

A hipótese “rotação planar rígida do retângulo” não foi demonstrada a partir da codificação kht++. Os pontos \(T_0,T_1,B_0,B_1\) são endpoints nas bordas superior/inferior da apresentação, não necessariamente os vértices de um quadrado. Logo, a afirmação de que a rotação concreta reduz as oito permutações a dois 4-ciclos não pode ser aplicada a \(T_b\) sem uma identificação geométrica adicional. As duas permutações calculadas acima são apenas o resultado de um modelo hipotético de quatro pontos colocados ciclicamente nos cantos de um quadrado; não constituem uma conclusão sobre a rotação de §7.8. Ver Etapa 90.
