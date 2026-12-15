# Etapa 149 — Realização local de H e reconstrução do referencial global — 14/12/2026

## 1. Objetivo

A Etapa 148 forneceu a estrutura completa de \(m004\) em termos de dois tetraedros ideais regulares e das transformações de colagem publicadas por Daly. O objetivo agora é realizar explicitamente o automorfismo simplicial \(H\) da Etapa 139 e separar o que pode ser calculado em referenciais locais daquilo que exige o desenvolvimento global dos tetraedros em \(\mathbb H^3\).

O resultado desta etapa é uma realização exata, por duas transformações de Möbius, das duas restrições locais de \(H\). Elas são inversas quando expressas nos referenciais normalizados separadamente. Isso ainda não determina a transformação global de \(\mathbb H^3\), porque os referenciais locais dos dois tetraedros não foram identificados com um referencial comum.

## 2. Dados combinatórios já fixados

Da Etapa 139, mantemos as ações locais:
\[
H:T_0\longrightarrow T_1,\qquad q_0=(0,3,1,2),
\]
\[
H:T_1\longrightarrow T_0,\qquad q_1=(0,2,3,1).
\]
Cada tupla lista as imagens dos vértices locais \(0,1,2,3\). Os dois mapas são permutações pares, compatíveis com a preservação da orientação tridimensional por \(H\).

Na estrutura completa, os tetraedros são regulares ideais e têm parâmetro:
\[
\omega=e^{i\pi/3},\qquad \omega^2=\omega-1,\qquad \omega^3=-1.
\]
Em cada referencial local, normalizamos os quatro vértices como:
\[
v_0=\infty,\quad v_1=0,\quad v_2=1,\quad v_3=\omega.
\]
Essa normalização é feita separadamente em \(T_0\) e \(T_1\). Não significa que os dois tetraedros ocupem a mesma posição no espaço hiperbólico.

## 3. Transformação local de T0 para T1

A transformação de Möbius que realiza \(q_0\) nos referenciais locais deve satisfazer:
\[
\infty\mapsto\infty,\qquad 0\mapsto\omega,\qquad 1\mapsto0.
\]
Uma transformação que fixa \(\infty\) é afim. As duas últimas condições determinam:
\[
\boxed{A(w)=\omega(1-w).}
\]
Verificamos também o quarto vértice:
\[
A(\omega)=\omega(1-\omega)=1,
\]
pois \(1-\omega=\omega^{-1}\). Portanto:
\[
(\infty,0,1,\omega)\xmapsto{A}(\infty,\omega,0,1),
\]
exatamente a permutação \(q_0=(0,3,1,2)\).

Como \(A\) é uma transformação de Möbius, estende-se a uma isometria orientadora de \(\mathbb H^3\) entre os tetraedros ideais normalizados.

## 4. Transformação local de T1 para T0

A restrição inversa deve realizar \(q_1=(0,2,3,1)\), isto é:
\[
\infty\mapsto\infty,\qquad 0\mapsto1,\qquad 1\mapsto\omega.
\]
A transformação afim correspondente é:
\[
\boxed{B(w)=1+\omega^2w.}
\]
O quarto vértice é levado corretamente:
\[
B(\omega)=1+\omega^3=0.
\]
Logo:
\[
(\infty,0,1,\omega)\xmapsto{B}(\infty,1,\omega,0),
\]
que realiza \(q_1\).

As duas transformações são inversas:
\[
\begin{aligned}
B(A(w))
&=1+\omega^2\bigl(\omega-\omega w\bigr)\\
&=1+\omega^3-\omega^3w\\
&=w,
\end{aligned}
\]
e, analogamente, \(A(B(w))=w\), usando \(\omega^3=-1\).

Assim, a condição combinatória \(H^2=1\) aparece exatamente nas coordenadas locais:
\[
\boxed{B\circ A=A\circ B=\operatorname{id}.}
\]

## 5. O que foi efetivamente realizado

As fórmulas \(A\) e \(B\) são mapas entre dois modelos normalizados de tetraedros. Elas demonstram que:
- a permutação local de \(H:T_0\to T_1\) é realizada por uma isometria hiperbólica explícita;
- a permutação local de \(H:T_1\to T_0\) também é realizada explicitamente;
- as duas restrições são inversas, como exige \(H^2=1\);
- não foi necessário aproximar \(\omega\) numericamente.

O cálculo não determina, por si só, uma única transformação de Möbius global \(A_H\) no referencial comum do desenvolvimento universal. Os referenciais locais foram normalizados independentemente; a mudança de referencial que posiciona \(T_1\) em relação a \(T_0\) ainda precisa ser reconstruída pelas colagens.

## 6. Equação que falta para obter a isometria global

Sejam:
\[
\chi_0:\widehat T_0\to\mathbb H^3,\qquad
\chi_1:\widehat T_1\to\mathbb H^3
\]
as aplicações de desenvolvimento dos tetraedros normalizados em seus referenciais locais. A transformação global induzida por \(H\), vista a partir de \(T_0\), será:
\[
A_H=\chi_1\circ A\circ\chi_0^{-1}.
\]
A expressão correspondente a partir de \(T_1\) é:
\[
A_H=\chi_0\circ B\circ\chi_1^{-1}.
\]
A compatibilidade dessas duas expressões depende das aplicações \(\chi_0,\chi_1\), que são determinadas pelas colagens e pela escolha coerente de desenvolvimento.

Portanto, o cálculo restante é obter a mudança de referencial:
\[
G=\chi_1^{-1}\circ\chi_0
\]
(ou a convenção inversa, desde que mantida consistentemente) a partir das quatro identificações de faces da triangulação. Com \(G\) conhecido, a transformação global pode ser escrita em um único referencial e seus pontos fixos em \(\partial\mathbb H^3\) podem ser calculados.

Atenção: as transformações \(x,y\) da Etapa 148 são geradores de colagem/holonomia no modelo de Daly. Não se pode simplesmente identificá-las com \(A\), \(B\) ou \(A_H\). Primeiro é necessário estabelecer a correspondência marcada entre as faces do diagrama de Daly e as faces locais da assinatura SnapPy cPcbbbiht_BaCB.

## 7. Controle independente pelo SnapPy

A documentação do SnapPy 3.3.2 fornece duas verificações importantes:
1. canonical_retriangulation(verified=True) permite obter a triangulação canônica verificada;
2. K.isomorphisms_to(K) retorna a lista completa de isomorfismos combinatórios da triangulação canônica.

A documentação de isometrias registra ainda que cada isomorfismo contém uma matriz para a ação no toro cusp, com as colunas representando as imagens do meridiano e da longitude. Para \(m004\), a assinatura de isometria é cPcbbbiht, e a triangulação decorada é cPcbbbiht_BaCB.

Esses dados oferecem um controle independente para a próxima etapa: a ação periférica da isometria reconstruída a partir de \(G,A,B\) deve coincidir com a matriz periférica do isomorfismo SnapPy que representa \(H\). A documentação demonstra a disponibilidade desses métodos, mas não publica, nas páginas consultadas, a saída individual do isomorfismo que corresponde à rotulagem marcada de \(H\). Não atribuímos aqui um índice de lista ou uma matriz periférica não observada.

## 8. Resultado e classificação

- **Demonstrado por cálculo exato:** a restrição local \(T_0\to T_1\) de \(H\) é \(A(w)=\omega(1-w)\).
- **Demonstrado por cálculo exato:** a restrição local \(T_1\to T_0\) é \(B(w)=1+\omega^2w\).
- **Verificado:** \(A\) e \(B\) realizam as permutações de vértices da Etapa 139 e são inversas.
- **Não determinado:** a mudança de referencial entre os tetraedros no desenvolvimento comum.
- **Não determinado:** a transformação global \(A_H\) em um único referencial de \(\partial\mathbb H^3\).
- **Não determinado:** os pontos fixos ideais e o eixo geodésico global de \(H\).
- **Não determinado:** a identificação orientada de \(H\) com \(h_1\) ou \(h_2\), e o puncture especial \(*\).

## 9. Próxima etapa

A Etapa 150 deve reconstruir a mudança de referencial usando as quatro colagens SnapPea e uma correspondência marcada entre as faces da triangulação e as faces do diagrama de Daly. O teste decisivo será calcular \(G\) por três vértices de uma face comum e verificar a mesma transformação nas demais faces. Depois, compor com \(A\) e \(B\), calcular os pontos fixos da transformação global e comparar sua ação no toro cusp com a matriz periférica fornecida pelo SnapPy.

Se as convenções de orientação ou de rotulagem não puderem ser alinhadas sem ambiguidade, a lacuna deve permanecer explícita; não se deve escolher a identificação por semelhança visual.

## 10. Referências

- Charles Daly, *Computer Assisted Projective Rigidity*, 2024, §3.1, Figura 1 e Equações (10)–(12). https://arxiv.org/abs/2408.08405
- SnapPy 3.3.2, “Canonical retriangulation and isometry signature”. https://www.math.uic.edu/t3m/SnapPy/verify_canon.html
- SnapPy 3.3.2, “Triangulation”, método isomorphisms_to. https://snappy.computop.org/triangulation.html
- SnapPy 3.3.2, “Additional Classes”, métodos SymmetryGroup.isometries() e is_full_group(). https://snappy.computop.org/additional_classes.html
- Kang e Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, §5. https://arxiv.org/abs/math/0410541
- Diário de pesquisa, Etapas 138–148.
