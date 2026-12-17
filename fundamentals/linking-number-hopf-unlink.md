# Número de enlace, enlace de Hopf y enlace trivial

## 1. Convenções

Seja (L=K_1\cup K_2\) um enlace orientado de duas componentes e (D\) um diagrama regular orientado. Em cada cruzamento misto (um ramo de (K_1\) e outro de (K_2\)), atribui-se o sinal usual (+1\) ou (-1\), usando a orientação fixa do plano e as orientações dos ramos.

Defina
[
\operatorname{lk}(K_1,K_2)=\frac12\sum_{c\text{ misto}}\operatorname{sgn}(c).
]
A convenção global de sinais pode trocar o sinal do número, mas não altera seu módulo nem a distinção entre zero e não zero.

## 2. Por que a soma é par

Ao percorrer uma componente e observar as passagens por cima/baixo em relação à outra, as mudanças de estado ocorrem em pares. Equivalentemente, a soma algébrica dos cruzamentos mistos é sempre par. Assim, a metade acima é um inteiro.

Uma formulação geométrica equivalente, para componentes disjuntas orientadas em (S^3\), é o número de interseção algébrica de (K_1\) com uma superfície orientada cuja borda é (K_2\). Essa interpretação independe do diagrama e explica a integridade e a invariância topológica.

## 3. Verificação pelos movimentos de Reidemeister

- **R1:** envolve um único ramo; o cruzamento criado é autocruzamento de uma componente. Não altera a soma dos cruzamentos mistos.
- **R2:** se os dois ramos pertencem a componentes diferentes, surgem dois cruzamentos mistos com sinais opostos; a soma permanece. Se pertencem à mesma componente, não contribuem para a soma mista.
- **R3:** os três cruzamentos persistem, os ramos mantêm suas identidades e orientações, e os sinais correspondentes são preservados. Logo, a soma mista não muda.

Portanto, (operatorname{lk}(K_1,K_2)) é invariante sob isotopia plana e R1–R3. Pelo teorema de Reidemeister, é um invariante do enlace orientado. Inverter a orientação de exatamente uma componente troca o sinal; inverter ambas preserva-o.

## 4. Enlace trivial de duas componentes

O enlace trivial (unlink) admite um diagrama com duas curvas simples disjuntas e nenhum cruzamento misto. Logo,
[
\operatorname{lk}(U_1,U_2)=0.
]
A igualdade zero é necessária para ser o unlink, mas não suficiente: existem enlaces não triviais com número de enlace zero. Portanto, o número de enlace é um detector parcial, não uma classificação completa.

## 5. Enlace de Hopf

O enlace de Hopf padrão tem duas componentes e dois cruzamentos mistos. Com orientações coerentes usuais, os dois sinais coincidem, de modo que
[
\operatorname{lk}(H_1,H_2)=\frac12(+1+1)=1,
]
ou (-1) se invertermos a orientação de exatamente uma componente.

Como o unlink tem número de enlace zero e o enlace de Hopf tem número de enlace de módulo um, eles não são ambientemente isotópicos. Isso prova a não trivialidade do enlace de Hopf sem depender apenas da aparência do desenho.

## 6. Limites do argumento

- O número de enlace distingue Hopf do unlink.
- Não distingue todos os enlaces: diferentes enlaces podem compartilhar o mesmo número de enlace.
- Para enlaces com mais de duas componentes, calcula-se (operatorname{lk}(K_i,K_j)) para cada par; a matriz de números de enlace é um invariante útil, mas ainda incompleto.
- O número de enlace depende das orientações no sinal; o valor absoluto é independente da inversão de orientação de uma componente.

## 7. Próximas verificações

1. Construir diagramas orientados explícitos do unlink e do Hopf, com os sinais anotados.
2. Implementar um verificador de sinais a partir de dados combinatórios de cruzamentos, sem confundir esse teste com uma prova da invariância.
3. Estudar exemplos de enlaces não triviais com número de enlace zero.
4. Avançar para o polinômio de Alexander, que contém informação além do número de enlace.

## 8. Estatuto

O número de enlace e suas propriedades são resultados clássicos. A prova diagramática acima usa as relações locais R1–R3; a interpretação por interseção com uma superfície fornece uma justificativa geométrica independente. Não há alegação de novidade.
