# Determinante dos caracteres e imagem das unidades de Bass em \(K^+\)

## 1. Objetivo e cuidado com os mapas

Os capítulos 22–26 determinaram \(\operatorname{Wh}(C_7)\) como grupo livre de posto 2, construíram duas unidades de Bass e encontraram uma base fundamental \(\alpha,\beta\) para as unidades do subcampo real
\[
K^+=\mathbb Q(\zeta+\zeta^{-1}),\qquad
\alpha=\zeta+\zeta^{-1},\quad
\beta=\zeta^2+\zeta^{-2}=\alpha^2-2.
\]

Agora calculamos exatamente as imagens das duas unidades de Bass sob os caracteres não triviais. A conclusão será uma comparação de reticulados na unidade real, não uma afirmação prematura de que as duas classes constituem uma base integral de \(\operatorname{Wh}(C_7)\).

## 2. Decomposição racional e determinantes

Para \(C_7=\langle t\rangle\), a decomposição racional é
\[
\mathbb Q[C_7]\cong\mathbb Q\times\mathbb Q(\zeta_7).
\]
A avaliação em \(t=1\) é o componente racional; as avaliações \(t\mapsto\zeta^j\), \(j=1,\ldots,6\), são conjugadas no componente ciclotômico.

Uma unidade \(u(t)\in\mathbb Z[C_7]^\times\) determina, por avaliação, um elemento \(u(\zeta)\in\mathbb Z[\zeta_7]^\times\). A classe de \(u\) em \(K_1\) é representada por essa unidade escalar no componente ciclotômico, juntamente com sua avaliação de aumento no componente racional. As unidades triviais \(\pm t^r\) avaliam em raízes da unidade; por isso desaparecem ao passar ao quociente apropriado por raízes da unidade.

Para comparar com o subcampo real, usamos o produto com o conjugado:
\[
N^+_{\rm rel}(u(\zeta))=u(\zeta)\overline{u(\zeta)}.
\]
Ele é uma unidade de \(K^+\), positiva em todos os embeddings reais. Esse produto é a norma relativa \(K/K^+\). Observe que tomar a norma relativa pode duplicar o reticulado logarítmico; portanto não se deve confundir diretamente as coordenadas da norma com as coordenadas da unidade ciclotômica original.

## 3. Primeira unidade de Bass

Para
\[
u_{2,3}(t)=(1+t)^3-(1+t+\cdots+t^6),
\]
a avaliação em um caráter não trivial é
\[
u_{2,3}(\zeta^j)=(1+\zeta^j)^3.
\]
Tomando a norma relativa:
\[
\begin{aligned}
u_{2,3}(\zeta^j)\overline{u_{2,3}(\zeta^j)}
&=((1+\zeta^j)(1+\zeta^{-j}))^3\\
&=(2+\zeta^j+\zeta^{-j})^3.
\end{aligned}
\]
Para \(j=1\), isso é \((2+\alpha)^3\). Em \(\mathbb Z[\alpha]\), a identidade exata é
\[
\boxed{(2+\alpha)^3=\alpha^{-6}\beta^{-6}.}
\]
Logo a coordenada de sua norma relativa, na base fundamental \((\alpha,\beta)\), é \((-6,-6)\).

## 4. Segunda unidade de Bass

Para
\[
u_{3,6}(t)=(1+t+t^2)^6-104(1+t+\cdots+t^6),
\]
a avaliação não trivial é
\[
u_{3,6}(\zeta^j)=(1+\zeta^j+\zeta^{2j})^6.
\]
A norma relativa satisfaz
\[
\begin{aligned}
u_{3,6}(\zeta^j)\overline{u_{3,6}(\zeta^j)}
&=((1+\zeta^j+\zeta^{2j})(1+\zeta^{-j}+\zeta^{-2j}))^6\\
&=(3+2(\zeta^j+\zeta^{-j})+\zeta^{2j}+\zeta^{-2j})^6.
\end{aligned}
\]
Como \(\zeta^{2j}+\zeta^{-2j}=(\zeta^j+\zeta^{-j})^2-2\), para \(j=1\) o fator interno é
\[
1+2\alpha+\alpha^2=(1+\alpha)^2.
\]
Assim,
\[
N^+_{\rm rel}(u_{3,6}(\zeta))=(1+\alpha)^{12}.
\]
A identidade exata no anel de inteiros é
\[
\boxed{(1+\alpha)^{12}=\beta^{-12}.}
\]
A coordenada da norma relativa é, portanto, \((0,-12)\).

## 5. Comparação de reticulados

As duas colunas de coordenadas das normas relativas são
\[
B_N=
\begin{pmatrix}
-6&0\\
-6&-12
\end{pmatrix},
\qquad |\det B_N|=72.
\]
Como a norma relativa dobra o mapa logarítmico, as coordenadas correspondentes antes de tomar a norma são
\[
B=
\begin{pmatrix}
-3&0\\
-3&-6
\end{pmatrix},
\qquad |\det B|=18,
\]
sob a identificação da unidade ciclotômica módulo raízes da unidade com a unidade real correspondente. Essa identificação é válida para o campo ciclotômico de primo condutor \(7\), cujo índice de unidades de Hasse é \(1\).

Portanto, as duas unidades de Bass exibidas geram um subgrupo de índice \(18\) no grupo completo \(E^+\) de unidades reais, enquanto suas normas relativas geram um subgrupo de índice \(72\) no reticulado das normas relativas. O capítulo 29 mostra que a condição residual do quadrado de Milnor restringe \(\operatorname{Wh}(C_7)\) ao subgrupo \(E_0\subset E^+\) de índice \(3\); assim, o índice dessas duas classes no grupo de Whitehead é \(18/3=6\).

**Limite importante:** este cálculo não prova que as duas classes de Bass gerem todo \(\operatorname{Wh}(C_7)\). A identificação integral entre o determinante de \(K_1(\mathbb Z[C_7])\), a imagem do anel de grupo e o reticulado de unidades requer controlar o índice da ordem \(\mathbb Z[C_7]\) na ordem maximal e o núcleo de \(K_1\) (incluindo \(SK_1\)). O resultado seguro aqui é o cálculo exato das imagens e dos índices dos subgrupos que elas geram no reticulado real identificado.

## 6. Verificador algébrico

O programa \`simulacoes/determinante_bass_c7.py\` trabalha em
\[
\mathbb Z[x]/(x^3+x^2-2x-1).
\]
Ele reduz produtos módulo o polinômio mínimo e verifica as duas identidades:
\[
(2+x)^3x^6(x^2-2)^6=1,
\]
\[
(1+x)^{12}(x^2-2)^{12}=1.
\]
As igualdades são exatas em coeficientes inteiros. O determinante \(72\) das normas relativas e \(18\) após dividir as coordenadas por \(2\) são calculados por aritmética inteira. O script não calcula \(SK_1\) nem o índice global da imagem de \(K_1\).

## 7. Estado epistemológico

| Afirmação | Estado |
|---|---|
| Avaliações de \(u_{2,3}\) e \(u_{3,6}\) | Identidades algébricas exatas |
| Normas relativas \((2+\alpha)^3\) e \((1+\alpha)^{12}\) | Identidades algébricas exatas |
| Coordenadas \((-6,-6)\) e \((0,-12)\) | Consequência da base fundamental do capítulo 26 |
| Determinantes \(72\) e \(18\) | Cálculo inteiro exato |
| As duas classes Bass são uma base de \(\operatorname{Wh}(C_7)\) | Não demonstrado |
| Coordenadas de \(\tau(f)\) para \(L(7,1)\to L(7,2)\) | Ainda não calculadas |

## 8. Próximo problema

O próximo passo é auditar o mapa integral
\[
K_1(\mathbb Z[C_7])\longrightarrow
K_1(\mathbb Q)\times K_1(\mathbb Q(\zeta_7))
\]
e determinar o efeito do condutor da ordem e de \(SK_1\). Só depois será legítimo converter o índice \(18\) do subgrupo de unidades exibido em um índice dentro de \(\operatorname{Wh}(C_7)\), ou afirmar que essas classes constituem uma base.

## Referências

- H. Bass, *Algebraic K-Theory*, W. A. Benjamin, 1968.
- H. Bass, “The Dirichlet unit theorem, induced characters, and Whitehead groups of finite groups”, *Topology* 4 (1966), 391–410.
- L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Springer, 1997.
- S. K. Sehgal, *Units in Integral Group Rings*, Longman, 1993.
- H. Cohen, *A Course in Computational Algebraic Number Theory*, Springer, 1993.
