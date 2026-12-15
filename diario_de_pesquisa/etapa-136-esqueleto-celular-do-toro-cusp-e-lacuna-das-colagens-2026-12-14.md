# Etapa 136 — Esqueleto celular do toro cusp e lacuna das colagens — 14/12/2026

## 1. Objetivo

Avançar na reconstrução do link do vértice ideal da triangulação de dois tetraedros do complemento do figure-eight, sem atribuir identificações que não estejam especificadas pela fonte.

Fonte primária: E. Kang e J. H. Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, *Geometry & Topology Monographs* 7 (2004), §5, Figura 6, pp. 252–253. PDF: https://arxiv.org/pdf/math/0410541

## 2. Dados publicados que estão explícitos

Kang–Rubinstein afirmam que a triangulação ideal do complemento do figure-eight tem:
- dois tetraedros \(T,T'\);
- duas arestas globais;
- um único toro cusp.

A Figura 6 rotula os oito vértices ideais por \(1,\ldots,8\) e apresenta as simetrias:
\[
f=(1234)(5876),\qquad h=(15)(26)(37)(48).
\]
O grupo é descrito como diedral \(D_4\), com \(f^4=h^2=1\) e \(hfh^{-1}=f^{-1}\).

A Figura 8 e a Tabela 1 descrevem a ação nos tipos de arcos normais do toro periférico. Esses dados foram transcritos e auditados na Etapa 135.

## 3. Contagem celular do link

Truncar os quatro vértices ideais de cada tetraedro produz quatro triângulos em cada tetraedro. Antes das colagens, temos:
\[
F=2\cdot4=8
\]
triângulos truncados e \(24\) lados.

As oito faces dos dois tetraedros são coladas em quatro pares. Cada colagem identifica os três lados correspondentes, de modo que o número de arestas no quociente do link é:
\[
E=\frac{24}{2}=12.
\]

O link é um toro, portanto sua característica de Euler é zero. Logo:
\[
V-E+F=0
\quad\Longrightarrow\quad
V=12-8=4.
\]

Assim, qualquer reconstrução celular correta deve produzir:
\[
\boxed{(V,E,F)=(4,12,8).}
\]
Essa contagem é uma verificação necessária para uma tabela de colagens, mas não determina sozinha as classes de vértices nem a ação pontual de \(h\).

## 4. O que a Figura 6 não determina de modo suficiente

A Figura 6 mostra os dois tetraedros, os rótulos \(A,B,C,D\) associados às faces e setas/orientações no desenho. Entretanto, a publicação não fornece junto à figura uma tabela textual explícita com as quatro aplicações afins de faces, isto é, as correspondências ordenadas entre os três vértices de cada face de \(T\) e os três vértices da face colada de \(T'\) (ou do próprio tetraedro).

A informação disponível permite reconhecer os tetraedros, as duas arestas globais e a ação sobre os vértices ideais; não é seguro reconstruir uma aplicação pontual no link apenas a partir da posição gráfica dos rótulos. Uma leitura equivocada de uma seta ou de uma face pode alterar as classes de vértices e, portanto, a localização aparente dos pontos fixos.

A Tabela 1 não supre essa lacuna: seus 24 símbolos \(A_i,B_i,C_i,D_i\) são tipos de arcos normais e não uma lista das 24 identificações laterais do link.

## 5. Consequência para os pontos fixos

A permutação \(h=(15)(26)(37)(48)\) nos vértices ideais não basta, por si só, para calcular os pontos fixos da transformação induzida no toro cusp. É necessário primeiro conhecer como os vértices truncados e os lados do link são colados.

Também não se pode concluir que \(h\) não tenha pontos fixos porque nenhum dos 24 tipos de arco normais é preservado individualmente. A ação em tipos de arcos é uma ação combinatória em objetos de dimensão um; pontos fixos podem ocorrer em vértices, no interior de arestas ou no interior de faces, conforme a realização simplicial e as identificações.

## 6. Próximo procedimento verificável

Para continuar, precisamos obter uma descrição completa das quatro colagens de faces da triangulação, com as imagens dos três vértices de cada face. Há três caminhos admissíveis:
1. localizar a tabela de colagens original da triangulação de Thurston usada na Figura 6;
2. recuperar a triangulação de dois tetraedros do complemento do figure-eight em uma fonte computacional (por exemplo, SnapPy), documentando a convenção de rotulagem e construindo uma correspondência explícita com \(1,\ldots,8\);
3. derivar as colagens a partir da figura somente se cada correspondência de vértices puder ser lida sem ambiguidade e validada independentemente pelas duas arestas globais, pela estrutura do toro e pelas permutações \(f,h\).

Uma fonte computacional pode oferecer uma triangulação combinatoriamente equivalente, mas não se deve presumir que sua rotulagem seja a de Kang–Rubinstein. Será necessário construir e registrar o isomorfismo de triangulações antes de transportar \(h\).

## 7. Resultado e classificação

- **Confirmado pela fonte:** dois tetraedros, duas arestas globais, um toro cusp.
- **Confirmado por contagem:** o link truncado tem oito faces triangulares, doze arestas e quatro vértices, com característica de Euler zero.
- **Confirmado pela fonte:** \(f=(1234)(5876)\) e \(h=(15)(26)(37)(48)\) na rotulagem dos vértices ideais.
- **Não determinado:** as quatro aplicações de colagem de faces em correspondência ordenada de vértices.
- **Não determinado:** classes concretas dos quatro vértices do link.
- **Não determinado:** pontos fixos de \(h\) no toro cusp e emparelhamento por \(f^2\).
- **Não determinado:** identificação desses pontos com extremos do tangle quociente ou com o puncture especial de KWZ.

## 8. Referências

- E. Kang e J. H. Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, *Geometry & Topology Monographs* 7 (2004), §5, Figura 6, pp. 252–253. https://arxiv.org/abs/math/0410541
- Diário de pesquisa, Etapas 133–135.
