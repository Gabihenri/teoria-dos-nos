# Unidades de Bass sob caracteres de \(C_7\): avaliações ciclotômicas e mapa logarítmico

## 1. Objetivo

O capítulo 22 determinou \(\operatorname{Wh}(C_7)\cong\mathbb Z^2\) e exibiu unidades de Bass. Agora examinamos suas imagens pelas representações unidimensionais
\[
\rho_j:C_7\to\mathbb C^\times,\qquad \rho_j(t)=\zeta^j,\quad
\zeta=e^{2\pi i/7},\quad j=1,\ldots,6.
\]
O objetivo é relacionar unidades no anel integral de grupo a unidades ciclotômicas e construir um mapa logarítmico explícito. Isso fornece dados algébricos concretos, mas ainda não calcula a torção de uma equivalência entre espaços lens.

## 2. Avaliação de uma unidade de Bass

Para \(k,m\) com \(k^m\equiv1\pmod7\), a unidade de Bass é
\[
u_{k,m}(t)=
(1+t+\cdots+t^{k-1})^m+
\frac{1-k^m}{7}(1+t+\cdots+t^6).
\]
Se \(j\not\equiv0\pmod7\), então
\[
1+\zeta^j+\cdots+\zeta^{6j}=0.
\]
Portanto,
\[
\begin{aligned}
\rho_j(u_{k,m})
&=(1+\zeta^j+\cdots+\zeta^{(k-1)j})^m\\
&=\boxed{\left(\frac{1-\zeta^{kj}}{1-\zeta^j}\right)^m}.
\end{aligned}
\]
A identidade é exata em \(\mathbb Q(\zeta)\), não uma aproximação numérica.

Para os dois exemplos do capítulo 22:
\[
\rho_j(u_{2,3})=(1+\zeta^j)^3,
\]
\[
\rho_j(u_{3,6})=(1+\zeta^j+\zeta^{2j})^6.
\]

## 3. Pares conjugados e três coordenadas reais

Como \(\overline{\zeta^j}=\zeta^{7-j}\), as avaliações para \(j\) e \(7-j\) são conjugadas. Assim, basta considerar \(j=1,2,3\) para obter os três pares de caracteres não reais.

Definimos o vetor logarítmico de uma unidade \(u\) por
\[
\ell(u)=
\big(
\log|\rho_1(u)|,\log|\rho_2(u)|,\log|\rho_3(u)|
\big)\in\mathbb R^3.
\]
Para unidades de aumento 1, o produto das três normas conjugadas é 1, e portanto
\[
\sum_{j=1}^3\log|\rho_j(u)|=0.
\]
Os vetores pertencem ao plano
\[
H=\{(x_1,x_2,x_3)\in\mathbb R^3:x_1+x_2+x_3=0\},
\]
de dimensão 2, em concordância com o posto de \(\operatorname{Wh}(C_7)\).

A aplicação logarítmica elimina raízes da unidade e converte multiplicação em adição:
\[
\ell(uv)=\ell(u)+\ell(v).
\]
Ela é útil para estudar independência e reguladores, mas uma tabela decimal não certifica independência integral nem determina uma base de \(\operatorname{Wh}(C_7)\).

## 4. Avaliações dos exemplos

Usando
\[
|\rho_j(u_{2,3})|=|1+\zeta^j|^3,\qquad
|\rho_j(u_{3,6})|=|1+\zeta^j+\zeta^{2j}|^6,
\]
obtemos os valores aproximados:

| \(j\) | \(|\rho_j(u_{2,3})|\) | \(\log|\rho_j(u_{2,3})|\) | \(|\rho_j(u_{3,6})|\) | \(\log|\rho_j(u_{3,6})|\) |
|---:|---:|---:|---:|---:|
| 1 | 5,850855 | 1,766588 | 128,704811 | 4,857521 |
| 2 | 1,939001 | 0,662173 | 0,029212 | −3,533176 |
| 3 | 0,088146 | −2,428761 | 0,265977 | −1,324346 |

Os valores são apresentados com seis casas decimais e servem como diagnóstico numérico. A identidade algébrica da seção 2 é a parte exata. As somas dos logaritmos são zero, dentro do arredondamento:
\[
1.766588+0.662173-2.428761\approx0,
\]
\[
4.857521-3.533176-1.324346\approx0.
\]

## 5. O que se pode concluir

1. As unidades de Bass escolhidas têm imagens explícitas em \(\mathbb Q(\zeta)^\times\).
2. O mapa logarítmico envia essas imagens ao plano real bidimensional \(H\).
3. Os vetores numéricos são não colineares nos dados exibidos; isso é evidência exploratória, não uma prova de que as classes escolhidas formem uma base integral.
4. Para obter uma base, ainda é necessário provar independência e calcular o índice ou regulador em relação à rede completa de unidades relevantes.
5. Mesmo uma base de \(\operatorname{Wh}(C_7)\) não determina \(\tau(f)\) sem uma equivalência celular específica e seu complexo de cadeias relativo.

## 6. Verificador

O programa \`simulacoes/avaliacoes_bass_c7.py\` executa duas verificações separadas:
- **exata:** constrói os polinômios no anel \(\mathbb Z[t]/(t^7-1)\) e verifica a identidade da avaliação após substituir \(t=\zeta^j\), usando a relação \(1+\zeta^j+\cdots+\zeta^{6j}=0\);
- **numérica:** calcula módulos e logaritmos para \(j=1,2,3\), registrando a precisão usada e a soma dos logaritmos.

O teste numérico não é certificado de independência algébrica. O programa não calcula regulador rigoroso, não prova que as unidades geram o grupo de unidades e não calcula torção de Whitehead de uma aplicação.

## 7. Próximo problema

O passo seguinte é obter uma descrição integral controlada da rede de unidades ciclotômicas reais e comparar o subgrupo gerado pelas unidades de Bass escolhidas com essa rede. Em paralelo, permanece necessário construir uma equivalência celular concreta entre \(L(7,1)\) e \(L(7,2)\) para calcular a torção dessa aplicação.

## Referências

- H. Bass, *Algebraic K-Theory*, W. A. Benjamin, 1968.
- H. Bass, “The Dirichlet unit theorem, induced characters, and Whitehead groups of finite groups”, *Topology* 4 (1966), 391–410.
- L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Springer, 1997.
- J. Milnor, “Whitehead torsion”, *Bulletin of the American Mathematical Society* 72 (1966), 358–426.
- A. Ranicki, *Notes on Reidemeister torsion*. [PDF](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/torsion.pdf).
