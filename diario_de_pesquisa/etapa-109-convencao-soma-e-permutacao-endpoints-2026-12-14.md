# Etapa 109 — Convenção da soma e permutação dos endpoints — 14/12/2026

## 1. Fonte primária examinada

Kotelskiy, Watson e Zibrowius, “Thin Links and Conway Spheres”, *Compositio Mathematica* 160 (2024), Figura 1, §7.8, Table 2, p. 1518–1519. DOI: 10.1112/S0010437X24007152.

PDF/HTML: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf/thin_links_and_conway_spheres.pdf

## 2. Duas operações de rotação que não podem ser confundidas

A Figura 1, p. 1471, fixa a convenção geral de colagem \(T_1\cup T_2\): a decomposição alternativa é obtida isotopando/rotacionando \(T_2\) ao redor do eixo vertical. Essa convenção é usada para definir o fechamento racional e a soma/união de tangles.

Já §7.8, p. 1518, afirma especificamente que \(T_b\) é obtido como tangle sum de duas cópias de \(T_{4_1}\), depois de rotacionar uma delas por \(\pi/2\).

São afirmações em contextos diferentes:
- Figura 1: convenção de colagem da soma/união de Conway tangles;
- §7.8: simetria adicional aplicada a um dos fatores \(T_{4_1}\) antes de formar \(T_b\).

Não se deve substituir uma pela outra, nem inferir a classe modular da rotação de §7.8 diretamente da Figura 1.

## 3. Informação topológica que a fonte realmente fornece

A fonte estabelece:
1. \(T_b\) é soma de duas cópias de \(T_{4_1}\);
2. um dos fatores sofre rotação por \(\pi/2\);
3. a soma resultante é o tangle desenhado como \(T_b\) na Table 2.

A fonte não fornece em §7.8:
- nomes \(T_0,T_1,B_0,B_1\) para os quatro extremos dos fatores;
- orientação cíclica explícita dos quatro extremos antes e depois da rotação;
- identificação ponto a ponto da fronteira usada para colar;
- uma palavra no grupo de mapeamentos da esfera quatro-puncturada;
- matriz de \(SL(2,\mathbb Z)\) associada à rotação.

A Figura de \(T_b\) é uma projeção de diagrama do tangle final; ela não é apresentada como diagrama de decomposição com a Conway sphere e os quatro endpoints de cada fator marcados. Portanto, não permite, sozinha, reconstruir a bijeção de endpoints da soma.

## 4. Modelo abstrato de endpoints: o que pode ser dito condicionalmente

Se os quatro extremos forem identificados com posições cíclicas \(e_0,e_1,e_2,e_3\) em uma seção transversal quadrada, uma rotação geométrica de \(+\pi/2\) em torno do eixo perpendicular ao quadrado induz a permutação cíclica
\[
e_0\mapsto e_1,\quad e_1\mapsto e_2,\quad
e_2\mapsto e_3,\quad e_3\mapsto e_0,
\]
ou sua inversa, conforme orientação do eixo e convenção de sentido.

Isso é apenas a ação em um modelo geométrico escolhido. Não identificamos \(e_i\) com \(T_i,B_i\) do input kht++, nem afirmamos que esse seja o eixo usado pelos autores em §7.8. A rotação espacial no interior da bola também precisa ser traduzida para o mapa da esfera de fronteira e para a convenção de parametrização do tangle.

## 5. Consequência para a matriz de slopes

Uma permutação cíclica dos quatro punctures não determina unicamente um elemento do grupo de mapeamentos apontado. A ação em punctures detecta apenas a imagem no quociente de permutação; elementos do núcleo puro podem agir trivialmente nos punctures e ainda alterar slopes.

Assim, mesmo que a permutação de endpoints seja recuperada de um diagrama, isso não basta para distinguir \(S\) de \(U^4S\), nem para provar a matriz candidata
\[
A=\begin{pmatrix}0&1\\-1&4\end{pmatrix}.
\]
Precisamos também de arcos parametrizadores ou de classes relativas/ciclos no recobrimento duplo que fixem a ação integral.

## 6. O que foi corrigido na estratégia

A etapa anterior propunha reconstruir a permutação dos quatro endpoints a partir do diagrama final de \(T_b\). A auditoria da fonte mostra que esse diagrama final não registra a decomposição marcada necessária. A estratégia precisa, portanto, mudar:
1. localizar o diagrama ou arquivo bruto que contenha a decomposição em fatores;
2. estabelecer uma identificação explícita entre endpoints do desenho e os endpoints do kht++;
3. calcular a permutação cíclica somente após fixar eixo, orientação e rótulos;
4. recuperar um dado de marcação adicional para distinguir classes no núcleo puro.

Não se deve inferir a permutação dos endpoints a partir apenas da palavra kht++ do tangle final.

## 7. Resultados classificados

- **Confirmado pela fonte primária:** \(T_b\) é soma de duas cópias de \(T_{4_1}\), uma rotacionada por \(\pi/2\).
- **Confirmado pela fonte primária:** Figura 1 estabelece uma convenção geral de colagem com rotação de \(T_2\) em torno do eixo vertical.
- **Confirmado:** esses dois enunciados pertencem a contextos distintos e não devem ser confundidos.
- **Condicional:** uma rotação de \(+\pi/2\) de um quadrado de endpoints induz um 4-ciclo, com sentido dependente da orientação.
- **Não determinado:** rotulagem real dos endpoints, eixo e sentido da rotação em §7.8.
- **Não determinado:** classe modular efetiva da rotação.
- **Condicional:** matriz \(A\).
- **Sem alegação de novidade.**

## 8. Referências

- Kotelskiy, Watson e Zibrowius, “Thin Links and Conway Spheres”, *Compositio Mathematica* 160 (2024), Figura 1, §7.8, Table 2. DOI: 10.1112/S0010437X24007152.
- Atlas kht++ KWZ21a: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html
- Diário de pesquisa, Etapas 100–108.
