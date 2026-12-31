# Índice das unidades de Bass em \(\operatorname{Wh}(C_7)\): condição residual e resultado exato

## 1. Resultado

Seja
\[
R=\mathbb Z[C_7],\quad O=\mathbb Z[\zeta_7],\quad
K^+=\mathbb Q(\zeta_7+\zeta_7^{-1}),
\]
e ponha
\[
\alpha=\zeta_7+\zeta_7^{-1},\qquad
\beta=\zeta_7^2+\zeta_7^{-2}.
\]
Pelo capítulo 26,
\[
E^+=\mathcal O_{K^+}^{\times}
=\langle-1,\alpha,\beta\rangle.
\]
Defina o subgrupo
\[
E_0=\{\alpha^a\beta^b:a,b\in\mathbb Z,\ a+b\equiv0\pmod3\}.
\]
O resultado deste capítulo é
\[
\boxed{\operatorname{Wh}(C_7)\cong E_0\cong\mathbb Z^2}
\]
e, para as duas unidades de Bass
\[
u_{2,3}(t)=(1+t)^3-\Phi_7(t),\qquad
u_{3,6}(t)=(1+t+t^2)^6-104\Phi_7(t),
\]
o subgrupo que elas geram tem índice
\[
\boxed{[E_0:\langle[u_{2,3}],[u_{3,6}]\rangle]=6.}
\]
A identificação usa o quadrado de Milnor do capítulo 28, o teorema de \(SK_1\) para anéis de inteiros e a descrição explícita da redução residual. O cálculo de índice é então aritmética inteira exata.

## 2. Unidades do corpo ciclotômico

O corpo \(K=\mathbb Q(\zeta_7)\) é totalmente imaginário e \(K^+\) é seu subcampo real. As raízes da unidade em \(K\) são
\[
\mu(K)=\langle-\zeta_7\rangle\cong C_{14}.
\]
Mostramos que
\[
O^\times=\mu(K)\,E^+.
\]

De fato, para \(v\in O^\times\), o quociente \(v/\bar v\) é uma unidade algébrica. Para todo embedding \(\sigma:K\hookrightarrow\mathbb C\), como \(K/\mathbb Q\) é abeliano, \(\sigma\) comuta com a conjugação complexa e
\[
\left|\sigma(v/\bar v)\right|
=\left|\frac{\sigma(v)}{\overline{\sigma(v)}}\right|=1.
\]
Pelo teorema de Kronecker, \(v/\bar v\) é uma raiz da unidade. Como \(\mu(K)=\langle\zeta_7,-1\rangle\) e \(2\) é invertível módulo \(7\), existe \(j\) tal que
\[
(v/\bar v)=\zeta_7^{2j}.
\]
Então \(v\zeta_7^{-j}\) é fixado pela conjugação, portanto pertence a \(E^+\). Isso prova \(O^\times=\mu(K)E^+\). A interseção \(\mu(K)\cap E^+=\{\pm1\}\), como esperado.

## 3. Redução na única componente residual

Escreva \(\lambda=1-\zeta_7\). Temos
\[
O/(\lambda)\cong\mathbb F_7,\qquad \zeta_7\longmapsto1.
\]
Consequentemente,
\[
\alpha\longmapsto2,\qquad \beta\longmapsto2
\quad\text{em }\mathbb F_7^\times.
\]
O elemento \(2\) tem ordem \(3\) em \(\mathbb F_7^\times\), pois
\[
2^3=8\equiv1\pmod7,\qquad 2\not\equiv1\pmod7.
\]
Como \(\alpha,\beta\) são uma base fundamental módulo \(\{\pm1\}\), uma unidade real
\[
e=(-1)^\epsilon\alpha^a\beta^b
\]
tem resíduo
\[
\bar e=(-1)^\epsilon 2^{a+b}.
\]

O quadrado de Milnor exige que a redução da componente \(O^\times\) coincida com a redução da componente \(\mathbb Z^\times=\{\pm1\}\). Como o fator de raiz da unidade \(\zeta_7^j\) reduz a \(1\), e o fator \(-1\) reduz a \(-1\), a condição de compatibilidade é precisamente
\[
2^{a+b}\in\{1,-1\}.
\]
Mas
\[
\langle2\rangle=\{1,2,4\},\qquad
\{1,-1\}\cap\langle2\rangle=\{1\}.
\]
Logo
\[
a+b\equiv0\pmod3.
\]
Este é exatamente o subgrupo \(E_0\).

## 4. Identificação com o grupo de Whitehead

O capítulo 28 estabeleceu o quadrado cartesiano
\[
\mathbb Z[C_7]\cong
\mathbb Z\times_{\mathbb F_7}O.
\]
A sequência de Mayer–Vietoris, junto de \(K_2(\mathbb F_7)=0\), dá
\[
K_1(R)\cong
\ker\left(K_1(\mathbb Z)\oplus K_1(O)
\longrightarrow K_1(\mathbb F_7)\right).
\]
Pelo teorema de Bass–Milnor–Serre para o anel de inteiros de um corpo numérico,
\[
SK_1(O)=0,\qquad K_1(O)\cong O^\times.
\]
Também \(K_1(\mathbb Z)=\{\pm1\}\). Assim, o núcleo é o grupo de pares \((s,v)\in\{\pm1\}\times O^\times\) cujas reduções coincidem.

O grupo de unidades triviais \(\{\pm t^j\}\) corresponde aos pares \((\pm1,\pm\zeta_7^j)\). Ao quocientar por esse subgrupo, removemos exatamente o fator de raízes da unidade. Pela seção 3, as classes restantes são identificadas com \(E_0\). Portanto
\[
\operatorname{Wh}(C_7)\cong E_0.
\]
Em particular, \(E_0\) tem índice \(3\) em \(E^+\), e é livre abeliano de posto \(2\).

## 5. Coordenadas das unidades de Bass

O capítulo 27 calculou as normas relativas das avaliações ciclotômicas:
\[
N_{K/K^+}(u_{2,3}(\zeta_7))
=\alpha^{-6}\beta^{-6},
\]
\[
N_{K/K^+}(u_{3,6}(\zeta_7))
=\beta^{-12}.
\]
Pela decomposição \(O^\times=\mu(K)E^+\), escrevemos cada avaliação como raiz da unidade vezes unidade real. A norma relativa elimina a raiz da unidade e duplica os expoentes reais. Portanto, módulo raízes da unidade, as coordenadas são
\[
[u_{2,3}]\longleftrightarrow(-3,-3),\qquad
[u_{3,6}]\longleftrightarrow(0,-6)
\]
na base \((\alpha,\beta)\).

Ambas satisfazem a congruência \(a+b\equiv0\pmod3\), de modo que pertencem a \(E_0\). A matriz de coordenadas é
\[
B=
\begin{pmatrix}
-3&0\\
-3&-6
\end{pmatrix},
\qquad |\det B|=18.
\]
Uma base integral para \(E_0\), por exemplo, é
\[
\eta_1=\alpha\beta^{-1},\qquad
\eta_2=\beta^3.
\]
As colunas de \(B\) nas coordenadas \((\eta_1,\eta_2)\) são
\[
B_0=
\begin{pmatrix}
-3&0\\
-1&-2
\end{pmatrix},
\qquad |\det B_0|=6.
\]
Concluímos:
\[
\boxed{[E_0:\langle[u_{2,3}],[u_{3,6}]\rangle]=6.}
\]

## 6. Verificador exato

O programa \`simulacoes/indice_whitehead_bass_c7.py\` verifica:
- a ordem de \(2\) em \(\mathbb F_7^\times\) e a interseção \(\langle2\rangle\cap\{\pm1\}\);
- a condição \(a+b\equiv0\pmod3\);
- que \((1,0)\) e \((0,3)\) formam uma base do reticulado \(E_0\) na base \((\alpha,\beta)\);
- a transformação de coordenadas e o determinante \(6\).

O script verifica as contas inteiras. A identificação de \(K_1\) e o teorema \(SK_1(O)=0\) são entradas teóricas citadas, não resultados provados pelo programa.

## 7. Consequências e limites

| Afirmação | Estado |
|---|---|
| \(O^\times=\mu_{14}E^+\) | Prova via Kronecker e conjugação |
| Resíduos \(\bar\alpha=\bar\beta=2\) | Cálculo exato em \(\mathbb F_7\) |
| \(E_0\) tem índice \(3\) em \(E^+\) | Prova modular |
| \(\operatorname{Wh}(C_7)\cong E_0\) | Consequência do quadrado de Milnor e \(SK_1(O)=0\) |
| Índice das duas unidades de Bass em \(\operatorname{Wh}(C_7)\) | \(6\), cálculo exato |
| Coordenadas da torção \(\tau(f)\) para \(L(7,1)\to L(7,2)\) | Ainda não calculadas |

O índice \(18\) do capítulo 27 era relativo ao grupo completo \(E^+\). O grupo de Whitehead corresponde ao subgrupo residual \(E_0\), de índice \(3\); por isso o índice correto das duas unidades de Bass no grupo de Whitehead é \(18/3=6\), e não \(18\).

Este resultado identifica o índice do subgrupo gerado pelas duas unidades escolhidas. Não afirma que elas gerem todo o grupo de Whitehead nem fornece a torção de uma equivalência celular específica entre espaços lens.

## Referências

- H. Bass, J. Milnor e J.-P. Serre, “The solution of the congruence subgroup problem for \(SL_n\) (\(n\ge3\)) and \(Sp_{2n}\) (\(n\ge2\))”, *Publications Mathématiques de l'IHÉS* 33 (1967), 59–137.
- H. Bass, *Algebraic K-Theory*, W. A. Benjamin, 1968.
- C. Weibel, *The K-book: An Introduction to Algebraic K-theory*, Graduate Studies in Mathematics 145, AMS, 2013.
- L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Springer, 1997.
- S. Lang, *Algebraic Number Theory*, 2nd ed., Springer, 1994 (teorema de Kronecker para unidades).
