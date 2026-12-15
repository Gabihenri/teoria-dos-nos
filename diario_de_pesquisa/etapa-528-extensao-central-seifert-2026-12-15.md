# Etapa 528 — extensão central e ordem exata da fibra via Seifert — 15/12/2026

## Objetivo

Calcular a ordem exata da fibra central \(h\) para os preenchimentos esféricos do trevo com \(2\leq\Delta\leq5\), complementando a etapa 527. O caso \(\Delta=1\) continua separado: seu quociente triangular é trivial e \(\operatorname{ord}(h)=|p|\).

## Dados e apresentação Seifert

Mantemos
\[
\langle a,b,h\mid a^2=h,\ b^3=h,\ [h,a]=[h,b]=1,\ \mu^{p-6q}h^q=1\rangle,
\qquad \Delta=|p-6q|.
\]
Escreva \(s=\operatorname{sgn}(p-6q)\), de modo que \(p=6q+s\Delta\). Defina
\[
x_1=a,\qquad x_2=b^{-1},\qquad x_3=\mu^{-1}.
\]
Então
\[
x_1x_2x_3=1
\]
e as relações de Seifert podem ser escritas como
\[
x_1^2h^{-1}=1,\qquad x_2^3h=1,\qquad x_3^\Delta h^{-sq}=1.
\]
Trata-se de uma apresentação Seifert não normalizada, suficiente para ler os índices \((2,3,\Delta)\) e calcular o número de Euler racional na convenção correspondente. Com \(b_0=0\) e coeficientes \(\beta=(-1,1,-sq)\),
\[
\left|\ e\ \right|
=\left|-\left(\frac{-1}{2}+\frac{1}{3}-\frac{s q}{\Delta}\right)\right|
=\frac{|6q+s\Delta|}{6\Delta}
=\frac{|p|}{6\Delta}.
\]
A normalização individual dos coeficientes de Seifert depende da convenção para a seção e para a orientação da fibra; a ordem calculada abaixo é invariante por essas mudanças. Não se usa uma tabela normalizada sem explicitar tais convenções.

## Quociente triangular

Para \(2\leq\Delta\leq5\), a sequência de Seifert fornece
\[
1\longrightarrow\langle h\rangle
\longrightarrow\pi_1(M_{p/q})
\longrightarrow\Delta(2,3,\Delta)
\longrightarrow1.
\]
Os grupos triangulares orientados têm ordens
\[
|\Delta(2,3,\Delta)|=
\begin{cases}
6,&\Delta=2,\\
12,&\Delta=3,\\
24,&\Delta=4,\\
60,&\Delta=5.
\end{cases}
\]
Equivalentemente, se \(\chi_{\rm orb}=1/2+1/3+1/\Delta-1\), então
\[
\chi_{\rm orb}=\frac{1}{\Delta}-\frac16
=\frac{6-\Delta}{6\Delta},
\qquad |\Delta(2,3,\Delta)|=\frac{2}{\chi_{\rm orb}}.
\]

## Ordem do grupo total e da fibra

Para uma variedade de Seifert fechada orientável esférica com base \(S^2(\alpha_1,\alpha_2,\alpha_3)\), a fórmula de ordem do grupo fundamental é
\[
|\pi_1(M)|=\frac{4\alpha_1\alpha_2\alpha_3|e|}{\chi_{\rm orb}}.
\]
Aqui \(\alpha_1\alpha_2\alpha_3=6\Delta\) e \(|e|=|p|/(6\Delta)\). Logo
\[
|\pi_1(M_{p/q})|
=\frac{4|p|}{(6-\Delta)/(6\Delta)}
=\frac{24\Delta|p|}{6-\Delta}.
\]
Como \(\langle h\rangle\) é o núcleo da projeção sobre o grupo triangular,
\[
\operatorname{ord}(h)
=\frac{|\pi_1(M_{p/q})|}{|\Delta(2,3,\Delta)|}
=\frac{24\Delta|p|/(6-\Delta)}{12\Delta/(6-\Delta)}.
\]
Portanto,
\[
\boxed{\operatorname{ord}_{\pi_1}(h)=2|p|
\qquad(2\leq\Delta\leq5).}
\]

Combinando com a etapa 527:
\[
\boxed{
\operatorname{ord}(h)=
\begin{cases}
|p|,&\Delta=1,\\
2|p|,&2\leq\Delta\leq5,\\
\infty,&\Delta\geq6.
\end{cases}}
\]
O caso \(\Delta=0\), preenchimento paralelo à fibra, continua excluído.

## Relação com grupos binários poliédricos

Para \(\Delta=2,3,4,5\), o quociente triangular é respectivamente diedral \(D_3\), tetraédrico \(A_4\), octaédrico \(S_4\) e icosaédrico \(A_5\). O quociente do grupo total por \(\langle h^2\rangle\) tem núcleo central de ordem 2 e ordem duas vezes a do grupo triangular; sob a classificação das extensões centrais duplas, obtêm-se os grupos binários diedral, tetraédrico, octaédrico e icosaédrico. A identificação como grupo binário usa a classificação dessas extensões; o cálculo da ordem de \(h\) acima não depende dessa identificação.

## Verificação computacional

O script usa aritmética racional exata com Fraction, sem ponto flutuante. Percorre inclinações primitivas em uma faixa ampla, verifica os quatro tipos triangulares, a fórmula da ordem total e a divisão exata que fornece \(2|p|\). A verificação computacional testa a aritmética; a fórmula topológica de ordem é o teorema matemático invocado, não algo provado pelo script.

## Referências preliminares

- P. Orlik, *Seifert Manifolds*, para apresentações e invariantes de Seifert.
- W. P. Thurston, *The Geometry and Topology of Three-Manifolds*, para geometrias esféricas e grupos triangulares.
- D. Rolfsen, *Knots and Links*, para o grupo do trevo, sistema periférico e cirurgia de Dehn.

Conferir edição, páginas e convenções antes de citação formal. Não há alegação de originalidade.

## Homologação

Aguardar CI.
