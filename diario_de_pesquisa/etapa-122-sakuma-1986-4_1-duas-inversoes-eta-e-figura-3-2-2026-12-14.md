# Etapa 122 — Sakuma (1986): as duas inversões de \(4_1\), polinômios \(\eta\) e limites da identificação geométrica — 14/12/2026

## 1. Fonte primária

M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (Kinosaki, 1984), pp. 176–196, Kinokuniya, 1986. PDF disponibilizado na página acadêmica de Sakuma:
https://math.cs.kitami-it.ac.jp/~kouno/paper/Sakuma1985.pdf

Páginas relevantes: 187–188 (Proposição 3.6 e Figura 3.2); 191 (tabela dos 2-bridge knots).

## 2. Aplicação da classificação ao figure-eight

O figure-eight é o 2-bridge knot de tipo \((p,q)=(5,2)\). Na convenção da p. 187:
\[
p/q=5/2=[2,2].
\]
Temos
\[
q^2=4\not\equiv1\pmod5.
\]
Logo aplica-se a parte (1) da Proposição 3.6. As duas classes de inversões fortes são representadas pelas construções:
\[
I_1(a_1,a_3,\ldots;a_2/2,a_4/2,\ldots)
\quad\text{e}\quad
I_1(-a_n,-a_{n-2},\ldots;-a_{n-1}/2,-a_{n-3}/2,\ldots).
\]
Para \([a_1,a_2]=[2,2]\), os parâmetros reduzem-se a:
\[
I_1(2;1),\qquad I_1(-2;-1).
\]
Sakuma afirma que as duas inversões são inequivalentes. Isso concorda com \(\operatorname{Sym}^+(S^3,4_1)=D_2\) na tabela do apêndice.

## 3. Informação sobre eixos na Figura 3.2

Na prova da Proposição 3.6, Sakuma escreve que, no caso \(q^2\not\equiv1\pmod p\), o grupo de isometrias orientadas do exterior é gerado por \(f,h\), com:
\[
f^2=h^2=1,\qquad hfh^{-1}=f^{-1}.
\]
As duas involuções que invertem a orientação do nó são \(h\) e \(fh\). A Figura 3.2(1), p. 188, esquematiza:
- \(h\): rotação de \(\pi\) em torno do eixo \(\alpha\), desenhado verticalmente;
- \(fh\): rotação de \(\pi\) em torno do eixo \(\beta\), desenhado horizontalmente;
- \(f\): rotação de \(\pi\) em torno do eixo \(\gamma\).

A legenda da figura usa como exemplo ilustrativo \(q/p=[2,4,6,2]\), não o figure-eight. Portanto, a figura explica a estrutura da ação no caso \(q^2\not\equiv1\), mas não deve ser copiada como desenho específico do \(4_1\). Para \(4_1\), a aplicação rigorosa é a classificação algébrica acima e os modelos \(I_1(2;1)\), \(I_1(-2;-1)\) da Figura 2.5(a).

**Limite geométrico:** o texto e as figuras consultados não fornecem uma rotulagem dos quatro pontos da fronteira do tangle quociente do \(4_1\), nem uma identificação deles com a ordem dos fios da palavra kht++.

## 4. Segundo invariante que separa as duas inversões

A tabela do apêndice, p. 191, registra para \(4_1\), tipo \((5,2)\), grupo \(D_2\), amphicheiralidade A, os dois polinômios:
\[
\eta_1(t)=[2,-1,-1,1],
\qquad
\eta_2(t)=[-2,1,1,-1].
\]
A nota imediatamente anterior à tabela especifica que o primeiro polinômio é o da primeira construção \(I_1\) da Proposição 3.6 e o segundo é o da segunda construção \(I_1\).

Os dois polinômios são não nulos e opostos. Isso também é coerente com a Proposição 3.4(2), p. 186: para um nó hiperbólico amphicheiral com período 2, as duas inversões inequivalentes são relacionadas por uma simetria que reverte a orientação de \(S^3\), e seus \(\eta\)-polinômios são opostos.

Assim, temos duas verificações independentes da distinção:
1. KWZ21b distingue \(4_1^1\) e \(4_1^2\) pelos gradings absolutos.
2. Sakuma distingue as duas classes pelo \(\eta\)-polinômio.

## 5. O que ainda não pode ser identificado

Embora Sakuma forneça os modelos \(I_1(2;1)\) e \(I_1(-2;-1)\), a correspondência entre:
- \(I_1(2;1)\) e o rótulo \(4_1^1\) ou \(4_1^2\) de KWZ21b;
- o eixo \(\alpha\) ou \(\beta\) e a palavra específica do atlas;
- os quatro pontos do quociente e os rótulos de corte da palavra kht++;
- qualquer um desses pontos e o puncture especial \(*\) de KWZ19;

não está explicitada nas fontes examinadas.

A tabela Sakuma dá a ordem dos dois polinômios por construção \(I_1\), mas não uma identificação com o índice sobrescrito usado em KWZ21b em texto corrido. KWZ21b diz que segue a convenção de numeração de Sakuma, mas a comparação ainda exige reconstruir os dados de gradings/figuras sem inferência circular.

## 6. Próximo teste

1. Extrair com precisão os modelos \(I_1(2;1)\) e \(I_1(-2;-1)\) da Figura 2.5(a), p. 184, e desenhar as duas involuções em um diagrama explícito do \(4_1\).
2. Usar os dados absolutos de \(\chi(4_1^1)\) e \(\chi(4_1^2)\) em KWZ21b para determinar qual modelo corresponde a cada índice.
3. Comparar com a palavra do atlas apenas após fixar a convenção de framing e a ordem dos quatro extremos.
4. Tratar o puncture especial como dado adicional, não deduzi-lo do eixo sem fonte.

## 7. Classificação

- **Fato publicado:** \(4_1=K(5,2)\), e \(q^2\not\equiv1\pmod5\); há duas classes de inversões fortes, dadas por \(I_1(2;1)\) e \(I_1(-2;-1)\).
- **Fato publicado:** no modelo geral da Figura 3.2(1), as duas inversões são \(h\) e \(fh\), rotações de \(\pi\) em torno de \(\alpha\) e \(\beta\), respectivamente.
- **Fato publicado:** os dois \(\eta\)-polinômios de \(4_1\) são opostos e não nulos.
- **Confirmação independente:** os gradings absolutos de KWZ21b distinguem \(4_1^1\) e \(4_1^2\).
- **Não determinado:** correspondência entre eixos/modelos, índice de KWZ21b e palavra do atlas; também não determinado o extremo distinguido.
- **Sem alegação de novidade.**

## 8. Referências

- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (Kinosaki, 1984), 176–196, Kinokuniya, 1986; §§3 e Appendix.
- A. Kotelskiy, L. Watson, C. Zibrowius, “Khovanov homology and strong inversions”, *The Open Book Series* 5 (2022), 223–242; §4 e Tabela 1.
- A. Kotelskiy, L. Watson, C. Zibrowius, “Thin links and Conway spheres”, §7.6 e §7.8.
