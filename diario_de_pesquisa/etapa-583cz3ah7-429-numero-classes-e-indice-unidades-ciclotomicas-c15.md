# Etapa 583-CZ.3-AH.7.429 — número de classes e índice das unidades ciclotômicas em C15

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Lacuna abordada

As etapas AH.7.427–428 calcularam reduções de três unidades reais ciclotômicas, mas não provaram que elas geram todo o grupo de unidades. Aqui distinguimos cuidadosamente:
- o grupo completo de unidades (E(K^+));
- o grupo de unidades circulares de Sinnott (C(K^+));
- o subgrupo (U_0=\langle-1,\eta_2,\eta_4,\eta_7\rangle).

Não identificamos (U_0=C(K^+)) sem uma prova adicional de geração.

## 2. Corpo real e discriminante

Seja
\[
K^+=\mathbb Q(\zeta_{15}+\zeta_{15}^{-1}).
\]
Como \([\mathbb Q(\zeta_{15}):\mathbb Q]=\varphi(15)=8\), temos \([K^+:\mathbb Q]=4\), e (K^+) é totalmente real.

Pelo teorema do discriminante de subcorpos ciclotômicos (condutor–discriminante), o discriminante de (K^+) é o produto dos condutores dos três caracteres pares não triviais de condutor divisor de 15: 3, 5 e 15. Logo
\[
|D_{K^+}|=3\cdot5\cdot15=225.
\]
(Equivalente: (D_{K^+}=15^2).)

## 3. Número de classes por Minkowski

O limite de Minkowski para um corpo de grau (n=4), com (r_2=0), afirma que cada classe de ideais contém um ideal integral não nulo (\mathfrak a) com
\[
N(\mathfrak a)\le
\frac{4!}{4^4}\left(\frac4\pi\right)^0\sqrt{|D_{K^+}|}
=\frac{24}{256}\cdot15
=\frac{45}{32}
=1.40625.
\]
Como a norma de um ideal integral não nulo é um inteiro positivo, necessariamente (N(\mathfrak a)=1). O único ideal de norma 1 é o ideal unitário. Portanto toda classe é trivial:
\[
\boxed{h(K^+)=1.}
\]

## 4. Índice do grupo de unidades circulares de Sinnott

O teorema de índice de Sinnott, para o grupo de unidades circulares do subcampo real máximo de um corpo ciclotômico de condutor (m), dá
\[
[E(K^+):C(K^+)]=2^c h(K^+),
\qquad
c=0\ (g=1),\quad
c=2^{g-2}-g+1\ (g>1),
\]
onde (g) é o número de primos distintos que dividem (m). Aqui (m=15), (g=2), e
\[
c=2^0-2+1=0.
\]
Com (h(K^+)=1), segue
\[
\boxed{[E(K^+):C(K^+)]=1,\quad C(K^+)=E(K^+).}
\]
Assim, o grupo completo de unidades do subcampo real é o grupo de unidades circulares de Sinnott; o índice que faltava para esse grupo está determinado exatamente.

## 5. Limite importante: os três geradores específicos

O resultado anterior é sobre o grupo de Sinnott (C(K^+)), não automaticamente sobre o subgrupo (U_0). As unidades \(\eta_2,\eta_4,\eta_7\) pertencem ao grupo circular e são unidades reais, mas ainda não foi provado nesta etapa que
\[
U_0=\langle-1,\eta_2,\eta_4,\eta_7\rangle=C(K^+).
\]
É necessário comparar (U_0) com uma lista completa de geradores de Sinnott para o condutor 15, incluindo as contribuições provenientes dos divisores próprios 3 e 5, ou calcular um índice/regulador relativo com certificado exato. Portanto, não declaramos que \(\eta_2,\eta_4,\eta_7\) formam uma base fundamental.

## 6. Implicação e próxima lacuna em C15

Está demonstrado que o grupo completo de unidades de (K^+) não tem índice residual em relação ao grupo circular de Sinnott. Isso remove a possível obstrução de classe ideal para o grupo circular completo, mas não determina a imagem de todas as unidades de \(\mathcal O_{15}^{\times}\) no par de resíduos \(\mathbb F_{25}^{\times}\times\mathbb F_{81}^{\times}\): ainda é necessário:
1. escrever geradores completos do grupo circular de Sinnott em termos explícitos;
2. incluir as raízes da unidade \(\mu_{30}\) do corpo ciclotômico total;
3. impor a condição de compatibilidade em \(\mathbb F_{25}^{\times}\);
4. calcular a imagem resultante em \(K_1(C_0)\).

A dicotomia da fronteira de Mayer–Vietoris e a classe de \(F_3^{(4)}\) em \(\operatorname{Wh}(C_{15})\) permanecem abertas.

## Referências

- W. Sinnott, teorema de índice para unidades circulares em subcorpos reais máximos ciclotômicos; a fórmula geral e o expoente (c=2^{g-2}-g+1) para (g>1) são reproduzidos em *Circular units and class groups of abelian fields*, disponível em https://www.labmath.uqam.ca/~annales/volumes/28-12/PDF/121-136.pdf.
- O enunciado ([U(k):C(k)]=2^b h(k)) e a fórmula de (b) também são reproduzidos por L. V. Kuz'min, *On class number formulae for real abelian fields*, preprint 1994, https://archive.mpim-bonn.mpg.de/id/eprint/3673/1/preprint_1994_139.pdf.

**Estado:** prova matemática do número de classes e aplicação do teorema de índice; sem script ou CI remota nesta etapa.
