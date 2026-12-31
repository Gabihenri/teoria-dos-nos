# Subcampo ciclotômico real de \(\mathbb Q(\zeta_7)\): unidades e regulador candidato

## 1. Do grupo cíclico ao subcampo real

Seja \(\zeta=e^{2\pi i/7}\) e
\[
K=\mathbb Q(\zeta),\qquad K^+=\mathbb Q(\zeta+\zeta^{-1}).
\]
O corpo \(K\) tem grau \(\varphi(7)=6\), enquanto o subcampo real \(K^+\) tem grau 3. Seu grupo de Galois é cíclico de ordem 3. O teorema das unidades de Dirichlet prevê
\[
\mathcal O_{K^+}^{\times}\cong\{\pm1\}\times\mathbb Z^2.
\]
Logo o posto de unidades é 2, a mesma dimensão real que apareceu no mapa logarítmico do capítulo 23.

## 2. Polinômio mínimo

Defina
\[
\alpha=\zeta+\zeta^{-1}=2\cos(2\pi/7).
\]
Usando a recorrência \(S_0=2\), \(S_1=x\) e
\[
S_{n+1}(x)=xS_n(x)-S_{n-1}(x),
\]
temos \(S_n(\alpha)=\zeta^n+\zeta^{-n}\). Como \(\zeta^7=1\), \(S_7(\alpha)=2\). A fatoração exata é
\[
S_7(x)-2=(x-2)(x^3+x^2-2x-1)^2.
\]
Como \(\alpha\ne2\), segue
\[
\boxed{f(x)=x^3+x^2-2x-1}
\]
como polinômio mínimo de \(\alpha\).

O termo constante é \(-1\). Para um polinômio mínimo mônico cúbico, o produto das três raízes é o oposto do termo constante; portanto
\[
N_{K^+/\mathbb Q}(\alpha)=1.
\]
Assim, \(\alpha\) é uma unidade algébrica.

## 3. Unidades conjugadas

Os três embeddings reais de \(K^+\) enviam \(\alpha\) a
\[
\alpha_1=2\cos(2\pi/7),\quad
\alpha_2=2\cos(4\pi/7),\quad
\alpha_3=2\cos(6\pi/7).
\]
Além disso,
\[
\beta=\zeta^2+\zeta^{-2}=\alpha^2-2
\]
é conjugada de \(\alpha\) e também tem norma 1. Portanto \(\beta\) é unidade.

A relação \(\beta=\alpha^2-2\) não é uma relação multiplicativa entre unidades que permita concluir dependência ou independência de \(\alpha,\beta\). Para isso é preciso estudar o mapa logarítmico.

## 4. Mapa logarítmico e regulador candidato

Para uma unidade \(u\in\mathcal O_{K^+}^{\times}\), definimos
\[
\Lambda(u)=
(\log|\sigma_1(u)|,\log|\sigma_2(u)|,\log|\sigma_3(u)|).
\]
Como \(|N(u)|=1\), a soma das coordenadas é zero. O mapa toma valores no plano
\[
H=\{(x_1,x_2,x_3)\in\mathbb R^3:x_1+x_2+x_3=0\}.
\]

Para \(\alpha\) e \(\beta\), a matriz de duas coordenadas é
\[
M=
\begin{pmatrix}
\log|\alpha_1|&\log|\alpha_2|\\
\log|\beta_1|&\log|\beta_2|
\end{pmatrix}.
\]
O valor absoluto do determinante é um regulador do subgrupo gerado por \(\alpha,\beta\), relativamente à convenção de omitir a terceira coordenada. Ele não é automaticamente o regulador de todo o grupo de unidades: isso só vale se \(\alpha,\beta\) forem uma base integral.

Uma avaliação numérica fornece um candidato não nulo para o determinante. Para transformar isso em prova, seria necessário fornecer intervalos certificados para os logaritmos ou usar um argumento algébrico equivalente. Este capítulo não promove a evidência numérica a demonstração de independência.

## 5. Relação com as unidades de Bass

As avaliações dos elementos de Bass do capítulo 23 pertencem a \(\mathbb Q(\zeta)^\times\). Ao agrupar caracteres conjugados e considerar módulos, obtemos elementos do subcampo real. O mapa logarítmico remove as raízes da unidade e permite comparar o subgrupo gerado pelas unidades de Bass com a rede de unidades de \(K^+\).

A ligação é estrutural:
- \(\operatorname{Wh}(C_7)\) tem posto 2;
- \(\mathcal O_{K^+}^{\times}\) tem posto 2;
- unidades de Bass fornecem unidades explícitas cuja imagem pode ser estudada no espaço logarítmico.

Isso não identifica automaticamente os dois reticulados nem prova que as unidades de Bass escolhidas geram \(\operatorname{Wh}(C_7)\). Uma comparação integral exige normalização exata do mapa, controle de raízes da unidade e cálculo do índice.

## 6. Verificador exato

O programa \`simulacoes/unidades_ciclotomicas_reais.py\`:
1. constrói \(S_n(x)\) pela recorrência inteira;
2. verifica a fatoração de \(S_7(x)-2\);
3. verifica que \(f(x)=x^3+x^2-2x-1\) é mônico e tem termo constante \(-1\);
4. confirma simbolicamente \(\beta=\alpha^2-2\);
5. calcula aproximações dos embeddings e do determinante logarítmico, identificando-o como diagnóstico não certificado.

O verificador certifica as identidades polinomiais e as normas algébricas. O cálculo de logaritmos é numérico e não demonstra que \(\alpha,\beta\) formem uma base fundamental.

## 7. Estado epistemológico e próximo passo

| Afirmação | Estado |
|---|---|
| \([K^+:\mathbb Q]=3\) e posto de unidades 2 | Teorema clássico de Dirichlet |
| Polinômio mínimo de \(\alpha\) | Identidade algébrica exata |
| \(N(\alpha)=N(\beta)=1\) | Consequência algébrica exata |
| Independência multiplicativa de \(\alpha,\beta\) | Não demonstrada neste capítulo |
| \(\alpha,\beta\) formam base fundamental | Não afirmado |
| Índice do subgrupo de Bass em \(\operatorname{Wh}(C_7)\) | Ainda não calculado |

O próximo passo é provar a independência multiplicativa com um argumento rigoroso e determinar o índice da rede gerada, antes de relacioná-la integralmente ao grupo de Whitehead.

## Referências

- L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Springer, 1997.
- H. Cohen, *A Course in Computational Algebraic Number Theory*, Springer, 1993.
- J. Neukirch, *Algebraic Number Theory*, Springer, 1999.
- H. Bass, “The Dirichlet unit theorem, induced characters, and Whitehead groups of finite groups”, *Topology* 4 (1966), 391–410.
