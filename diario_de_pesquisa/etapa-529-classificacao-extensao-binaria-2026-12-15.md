# Etapa 529 — classificação da extensão binária — 15/12/2026

## Objetivo

Classificar o quociente da extensão central do grupo de cirurgia do trevo por \(\langle h^2\rangle\), para \(2\leq\Delta\leq5\), identificando a apresentação binária poliédrica. A ordem exata de \(h\) foi obtida na etapa 528.

## Apresentação e involução central

Partimos da apresentação
\[
G=\langle a,b,h\mid a^2=h,\ b^3=h,\ [h,a]=[h,b]=1,\ \mu^{p-6q}h^q=1\rangle,
\quad \mu=ab^{-1}.
\]
Ponha \(z=h\bmod\langle h^2\rangle\). Como \(\operatorname{ord}(h)=2|p|\), a classe \(z\) tem ordem exatamente 2. Defina
\[
x_1=a,\qquad x_2=b^{-1},\qquad x_3=\mu^{-1}.
\]
Então \(x_1x_2x_3=1\) e
\[
x_1^2=z,\qquad x_2^3=z.
\]
Escrevendo \(p-6q=s\Delta\), com \(s\in\{\pm1\}\), a relação de cirurgia implica
\[
x_3^\Delta=z^{sq}=z^q.
\]
Logo, no quociente \(G/\langle h^2\rangle\), temos a apresentação
\[
x_1x_2x_3=1,\quad x_1^2=x_2^3=z,\quad x_3^\Delta=z^q,\quad z^2=1,\quad [z,x_i]=1.
\]

## Normalização de paridade

### \(\Delta\) par

Se \(\Delta=2\) ou \(4\), então \(p=6q\pm\Delta\) é par. A primitividade \(\gcd(p,q)=1\) força \(q\) ímpar. Portanto
\[
x_3^\Delta=z.
\]
A apresentação já é a apresentação binária triangular padrão.

### \(\Delta\) ímpar

Se \(\Delta=3\) ou \(5\), a paridade de \(q\) pode variar. Escolha
\[
\varepsilon\equiv 1-q\pmod2,\qquad
x_1'=z^\varepsilon x_1,\quad x_2'=x_2,\quad
x_3'=(x_1'x_2')^{-1}=z^\varepsilon x_3.
\]
Como \(z^2=1\), temos
\[
(x_1')^2=z,\qquad (x_2')^3=z,
\]
e, usando \(\varepsilon\Delta+q\equiv1\pmod2\),
\[
(x_3')^\Delta=z^{\varepsilon\Delta+q}=z.
\]
Assim, também neste caso a apresentação pode ser normalizada para
\[
x_1'x_2'x_3'=1,\qquad
(x_1')^2=(x_2')^3=(x_3')^\Delta=z,\qquad z^2=1.
\]

## Identificação

A apresentação acima é a apresentação binária triangular de tipo \((2,3,\Delta)\). Para os quatro valores esféricos, os grupos resultantes são:

| \(\Delta\) | Grupo | Ordem |
|---:|---|---:|
| 2 | Binário diedral \( \mathrm{Dic}_3\) | 12 |
| 3 | Binário tetraédrico \(2T\cong \mathrm{SL}(2,3)\) | 24 |
| 4 | Binário octaédrico \(2O\) | 48 |
| 5 | Binário icosaédrico \(2I\cong \mathrm{SL}(2,5)\) | 120 |

Em particular,
\[
G/\langle h^2\rangle\cong
\begin{cases}
\mathrm{Dic}_3,&\Delta=2,\\
2T,&\Delta=3,\\
2O,&\Delta=4,\\
2I,&\Delta=5.
\end{cases}
\]
O núcleo da projeção para esse quociente é \(\langle h^2\rangle\), cíclico de ordem \(|p|\). Assim, a extensão central completa tem núcleo cíclico de ordem \(|p|\) sobre o grupo binário indicado. Não se afirma que \(G\) seja um produto direto ou um produto central específico sem classificar também a extensão por esse núcleo maior.

## Ordem e consistência

As ordens dos quocientes binários são duas vezes as ordens dos grupos triangulares ordinários:
\[
12,\ 24,\ 48,\ 120.
\]
Multiplicando por \(|\langle h^2\rangle|=|p|\), recuperamos as ordens totais da etapa 528:
\[
12|p|,\quad24|p|,\quad48|p|,\quad120|p|.
\]
Isso fornece uma verificação cruzada independente da decomposição da ordem em núcleo e quociente.

## Verificação computacional

O script percorre inclinações primitivas numa faixa simétrica de \(q\), verifica a restrição de paridade para \(\Delta\) par e a mudança de levantamento para \(\Delta\) ímpar. Confere também as ordens esperadas dos quatro grupos binários. O script certifica a aritmética da normalização; a identificação dos grupos usa a classificação padrão dos grupos triangulares binários e suas apresentações.

## Referências preliminares

- P. Orlik, *Seifert Manifolds*, para apresentações de Seifert e extensões centrais.
- J. Hempel, *3-Manifolds*, para variedades de Seifert e grupos fundamentais.
- J. H. Conway e D. A. Smith, *On Quaternions and Octonions*, para grupos poliédricos binários e sua descrição por quaternions.
- W. P. Thurston, *The Geometry and Topology of Three-Manifolds*, para grupos triangulares esféricos.

Conferir edições, páginas e convenções antes de citação formal. Não há alegação de originalidade.

## Homologação

Aguardar CI.
