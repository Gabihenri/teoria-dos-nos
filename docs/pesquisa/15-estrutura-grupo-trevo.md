# Estrutura do grupo do trevo: forma toroidal, centro e quociente livre

## 1. Objetivo e convenções

O capítulo 14 calculou o polinômio de Alexander a partir da apresentação
\[
G(3_1)=\langle x,y\mid xyx=yxy\rangle.
\]
Neste capítulo reescrevemos a apresentação e extraímos consequências algébricas para o centro e para o quociente pelo centro. A análise é de grupo fundamental; não substitui uma classificação geométrica do complemento do nó.

## 2. Da relação de trança à relação \(a^2=b^3\)

Defina
\[
a=xyx,\qquad b=xy.
\]
Pela relação de trança \(xyx=yxy\), substituímos o segundo fator de \(a^2\):
\[
a^2=(xyx)(xyx)=(xyx)(yxy)=xyxyxy=b^3.
\]
A transformação é reversível. De fato,
\[
x=b^{-1}a,\qquad y=a^{-1}b^2.
\]
Substituindo essas expressões, a igualdade \(xyx=yxy\) equivale a \(a^2=b^3\). Portanto,
\[
\boxed{G(3_1)\cong\langle a,b\mid a^2=b^3\rangle.}
\]

## 3. O elemento central

Ponha \(z=a^2=b^3\). Como \(z=a^2\), ele comuta com \(a\); como \(z=b^3\), comuta com \(b\). Como \(a,b\) geram o grupo, \(z\) é central:
\[
z\in Z(G(3_1)).
\]

Além disso, \(z\) tem ordem infinita. A abelianização da apresentação tem relação \(2[a]=3[b]\), logo é isomorfa a \(\mathbb Z\). Escolhendo um gerador \(m\) da abelianização, podemos escrever
\[
[a]=3m,\qquad [b]=2m,
\]
e assim \([z]=6m\ne0\). Portanto \(z\) não pode ter ordem finita.

## 4. Quociente pelo subgrupo central

Ao impor \(z=1\), obtemos \(a^2=1\) e \(b^3=1\), sem outra relação:
\[
G(3_1)/\langle z\rangle
\cong \langle \bar a,\bar b\mid \bar a^2=1,\bar b^3=1\rangle
\cong C_2*C_3.
\]
O produto livre não trivial \(C_2*C_3\) tem centro trivial. Se \(g\in Z(G(3_1))\), sua imagem no quociente central pertence ao centro de \(C_2*C_3\), portanto é trivial. Logo \(g\in\langle z\rangle\). Com a centralidade já demonstrada,
\[
\boxed{Z(G(3_1))=\langle z\rangle\cong\mathbb Z.}
\]

## 5. Abelianização e meridianos

A abelianização da apresentação original impõe \(2[x]+[y]=[x]+2[y]\), portanto \([x]=[y]\). Assim
\[
G(3_1)_{\mathrm{ab}}\cong\mathbb Z,
\]
gerado pela classe de um meridiano. Na apresentação toroidal, \(a\) e \(b\) representam classes \(3m\) e \(2m\), respectivamente, enquanto o elemento central representa \(6m\).

A distinção é importante: \(a,b\) não são meridianos primitivos na abelianização. O elemento central é uma potência correspondente a seis vezes a classe meridional, não o próprio meridiano.

## 6. Interpretação topológica e limites

A apresentação \(\langle a,b\mid a^2=b^3\rangle\) é a apresentação padrão do grupo do nó toroidal \(T(2,3)\). O centro infinito é compatível com a estrutura de Seifert do complemento do trevo. O quociente \(C_2*C_3\) registra a estrutura orbifold da base \(S^2(2,3)\) no caso do complemento.

Estas observações não demonstram, isoladamente, que todo espaço com esse grupo é homeomorfo ao complemento do trevo. Um grupo fundamental não determina em geral um espaço tridimensional. A identificação geométrica requer os resultados de classificação apropriados e dados periféricos.

## 7. Quadro de resultados

| Afirmação | Justificativa | Estatuto |
|---|---|---|
| \(G\cong\langle a,b\mid a^2=b^3\rangle\) | Mudança explícita e reversível de geradores | Demonstração algébrica |
| \(z=a^2=b^3\) é central | Comuta com os geradores | Demonstração algébrica |
| \(z\) tem ordem infinita | Imagem não nula na abelianização | Demonstração algébrica |
| \(G/\langle z\rangle\cong C_2*C_3\) | Apresentação quociente | Demonstração algébrica |
| \(Z(G)=\langle z\rangle\) | Centro trivial do produto livre | Demonstração usando resultado clássico |
| Complemento do trevo é Seifert-fibrado | Teoria clássica de nós toroidais | Resultado topológico citado |

## 8. Referências

- D. Rolfsen, *Knots and Links*, Publish or Perish, 1976.
- W. B. R. Lickorish, *An Introduction to Knot Theory*, Springer, 1997.
- P. Orlik, *Seifert Manifolds*, Lecture Notes in Mathematics 291, Springer, 1972.
