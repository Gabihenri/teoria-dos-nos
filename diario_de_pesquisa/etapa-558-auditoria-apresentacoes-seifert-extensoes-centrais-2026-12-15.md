# Etapa 558 — auditoria cruzada das apresentações de Seifert e das extensões centrais — 15/12/2026

## Objetivo

Confrontar as apresentações das Etapas 525–531 e 544–546 com invariantes de Seifert normalizados, verificar a fórmula do número racional de Euler, a ordem da fibra, o grupo binário quociente e a cohomologia das extensões centrais. Separar identidades provadas algebricamente, teoremas importados e verificações computacionais.

## 1. Convenção e apresentação de partida

Mantém-se a convenção periférica da Etapa 525:
\[
\mu=ab^{-1},\qquad h=a^2=b^3,\qquad
\lambda=h\mu^{-6}.
\]
O preenchimento primitivo \(p\mu+q\lambda\), com \(\gcd(p,q)=1\), impõe
\[
\mu^{p-6q}h^q=1.
\]
Ponha
\[
\Delta=|p-6q|>0,\qquad p-6q=s\Delta,\quad s\in\{\pm1\}.
\]
A apresentação de Seifert usada nas etapas 528–529 é
\[
x_1^2h^{-1}=1,\qquad x_2^3h=1,\qquad
x_3^\Delta h^{-sq}=1,\qquad x_1x_2x_3=1,
\]
com fibra central \(h\). Logo os dados não normalizados são
\[
b=0,\quad (\alpha_i,\beta_i)=
(2,-1),(3,1),(\Delta,-sq).
\]
Como \(\gcd(q,\Delta)=1\) para uma inclinação primitiva, todos os pares são coprimos.

## 2. Normalização explícita dos invariantes

Adotamos a convenção
\[
e=b-\sum_i\frac{\beta_i}{\alpha_i},
\]
compatível com a apresentação de grupo e com a referência de Nicolaescu. Para \(\Delta\ge2\), seja \(r\) o único inteiro
\[
1\le r\le\Delta-1,\qquad r\equiv-sq\pmod\Delta.
\]
Defina
\[
k_1=-1,\qquad k_2=0,\qquad
k_3=\frac{-sq-r}{\Delta}.
\]
Substituindo os geradores por \(x_i'=x_i h^{k_i}\), as relações locais passam a ter coeficientes normalizados
\[
\beta_1'=1,\qquad\beta_2'=1,\qquad\beta_3'=r.
\]
A relação global passa a ser
\[
x_1'x_2'x_3'h^{b'}=1,\qquad
b'=b-(k_1+k_2+k_3)=1+\frac{sq+r}{\Delta}.
\]
Portanto, na convenção fixada, os invariantes normalizados são
\[
\boxed{(b';(2,1),(3,1),(\Delta,r))}
\]
e o número racional de Euler é
\[
\begin{aligned}
e&=b'-\left(\frac12+\frac13+\frac r\Delta\right)\\
 &=\frac16+\frac{sq}{\Delta}
 =\boxed{\frac{sp}{6\Delta}}.
\end{aligned}
\]
Em particular,
\[
|e|=\frac{|p|}{6\Delta}.
\]
A normalização altera \(b\) e os representantes \(\beta_i\), mas preserva \(e\). Para \(\Delta=1\), o terceiro cone de ordem 1 é omitido; não se deve escrever \((1,r)\) como fibra excepcional.

## 3. Verificação da homologia e da ordem da fibra

A matriz de abelianização da apresentação com geradores \(x_1,x_2,h\) é
\[
R=
\begin{pmatrix}
2&0&-1\\
0&3&1\\
-\Delta&-\Delta&-sq
\end{pmatrix},
\qquad
\det R=-sp.
\]
Para \(2\le\Delta\le5\), a forma normal de Smith é
\[
\operatorname{SNF}(R)=\operatorname{diag}(1,1,|p|),
\]
logo \(H_1(M;\mathbb Z)\cong C_{|p|}\). Isso confirma o cálculo das Etapas 530–531, sem confundir a ordem da imagem de \(h\) na abelianização com a ordem de \(h\) no grupo.

Como
\[
\chi_{\rm orb}=\frac1\Delta-\frac16
=\frac{6-\Delta}{6\Delta}
\]
e a variedade é esférica para \(2\le\Delta\le5\), a fórmula de ordem do grupo de Seifert dá
\[
|\pi_1(M)|=\frac{4(2\cdot3\cdot\Delta)|e|}{\chi_{\rm orb}}
=\frac{24\Delta|p|}{6-\Delta}.
\]
O grupo triangular orientado tem ordem
\[
|\Gamma(2,3,\Delta)|=\frac{2}{\chi_{\rm orb}}
=\frac{12\Delta}{6-\Delta}.
\]
A sequência central então fornece
\[
\boxed{\operatorname{ord}(h)=
\frac{|\pi_1(M)|}{|\Gamma(2,3,\Delta)|}=2|p|}.
\]
Esta é a ordem no grupo total, não a ordem da imagem na abelianização.

## 4. Quociente binário e extensões por \(C_{|p|}\)

Como \(\operatorname{ord}(h)=2|p|\), o elemento \(z=h\bmod\langle h^2\rangle\) tem ordem 2 e o núcleo \(\langle h^2\rangle\) tem ordem \(|p|\). Após a mudança de levantamentos de paridade da Etapa 529, o quociente por \(\langle h^2\rangle\) admite a apresentação binária triangular
\[
x_1x_2x_3=1,\qquad
x_1^2=x_2^3=x_3^\Delta=z,\qquad
z^2=1,\quad[z,x_i]=1.
\]
Para \(\Delta=2,3,4,5\), os grupos são, respectivamente,
\[
\mathrm{Dic}_3,\quad 2T\cong SL(2,3),\quad
2O,\quad 2I\cong SL(2,5),
\]
de ordens \(12,24,48,120\). A identificação usa as apresentações padrão dos grupos binários; a igualdade de ordens, isoladamente, não seria suficiente.

As abelianizações desses grupos têm ordens \(4,3,2,1\), respectivamente. Como \(H_2(B_\Delta;\mathbb Z)=0\) para esses subgrupos finitos de \(SU(2)\), o teorema dos coeficientes universais dá
\[
H^2(B_\Delta;C_{|p|})
\cong\operatorname{Ext}^1(H_1(B_\Delta),C_{|p|}).
\]
A primitividade da inclinação implica \(4\mid p\) para \(\Delta=2\), \(3\mid p\) para \(\Delta=3\) e \(2\mid p\) para \(\Delta=4\). Consequentemente,
\[
\boxed{
H^2(B_\Delta;C_{|p|})\cong
C_4,\ C_3,\ C_2,\ 0
\quad(\Delta=2,3,4,5).
}
\]
Para \(\Delta=2,3,4\), a extensão de cirurgia é não cindida: se cindisse, a abelianização do produto \(C_{|p|}\times B_\Delta\) seria maior que \(C_{|p|}\). A classe é geradora em cada grupo cíclico de cohomologia (em \(\Delta=2\), com a identificação de núcleo fixada por \(x_1^4=h^2\)). Para \(\Delta=5\), \(H^2=0\), portanto a extensão central cinde.

## 5. Auditoria das coordenadas cohomológicas uniformes

Nas Etapas 544–546,
\[
\operatorname{coker}(A_\Delta)\cong
\mathbb Z\oplus C_g,\qquad g=\gcd(6,\Delta),\quad
L=\operatorname{lcm}(6,\Delta).
\]
As coordenadas propostas são
\[
\tau(d,a,b,c)=3a+2b\pmod g,
\]
\[
\nu(d,a,b,c)=-Ld+\frac L2a+\frac L3b+\frac L\Delta c.
\]
Ambas anulam as colunas de relações. Na classe de cirurgia
\(v=(0,1,-1,sq)\),
\[
(\tau,\nu)=\left(1,\frac{sLp}{6\Delta}\right)
=\left(1,\frac{sp}{g}\right).
\]
A coordenada livre da Etapa 544 é a oposta de \(\nu\); portanto as duas etapas são coerentes, desde que a orientação do gerador livre seja declarada.

**Aprimoramento da prova de sobrejetividade.** A Etapa 546 calculou que a rede gerada pelas imagens em \(\mathbb Z^2\) tem índice \(6/g\). Para tornar explícita a passagem ao produto \(\mathbb Z/g\oplus\mathbb Z\), acrescentamos o vetor \((g,0)\), que representa a relação de redução da primeira coordenada. O máximo divisor comum dos menores \(2\times2\) da matriz aumentada é
\[
\gcd\left(\frac6g,\ g\cdot
\gcd\left(L,\frac L2,\frac L3,\frac L\Delta\right)\right)
=\gcd(6/g,g)=1.
\]
Logo a rede aumentada é todo \(\mathbb Z^2\), o que prova diretamente a sobrejetividade das coordenadas conjuntas. Esta é uma explicitação do argumento, não uma alteração do resultado da Etapa 546.

## 6. Quadro de estado: demonstração versus computação

| Afirmação | Base matemática | Papel do verificador |
|---|---|---|
| Normalização \((b';(2,1),(3,1),(\Delta,r))\) | Mudança explícita de seção/levantamentos e fórmula \(e=b-\sum\beta_i/\alpha_i\) | Testa todos os pares primitivos em faixa finita |
| \(|e|=|p|/(6\Delta)\) | Identidade algébrica exata | Confere aritmética racional |
| \(\operatorname{ord}(h)=2|p|\), \(2\le\Delta\le5\) | Fórmula de ordem de Seifert e ordem do grupo triangular | Verifica a divisão exata |
| \(\operatorname{SNF}(R)=\operatorname{diag}(1,1,|p|)\) | Forma normal de Smith da matriz integral | Calcula SNF para exemplos primitivos |
| Tipos binários e suas ordens | Apresentações clássicas dos grupos binários poliédricos | Verifica ordens e relações de paridade |
| \(H^2(B_\Delta;C_{|p|})\) | Schur multiplier trivial + UCT + abelianizações | Verifica divisibilidades e ordens dos grupos Ext |
| Coordenadas \(\mathbb Z/g\oplus\mathbb Z\) | Cálculo de cokernel e menores da matriz aumentada | Confere os menores e as identidades em faixa finita |

## 7. Conclusão e limites

As apresentações das Etapas 525–531 são compatíveis com os invariantes de Seifert normalizados quando se usa explicitamente a convenção \(e=b-\sum\beta_i/\alpha_i\). A normalização não altera o número racional de Euler. A ordem da fibra \(2|p|\), a forma de Smith da abelianização, a identificação dos quocientes binários e os grupos \(H^2(B_\Delta;C_{|p|})\) são mutuamente consistentes para \(2\le\Delta\le5\). As coordenadas uniformes das Etapas 544–546 também são coerentes; a prova da sobrejetividade foi tornada explícita por uma matriz aumentada.

A etapa não transforma verificações computacionais em provas topológicas. A conclusão sobre \(H_2(B_\Delta;\mathbb Z)\) é um resultado importado da literatura; a classificação dos grupos binários também é clássica. Nada aqui classifica homeomorfismos das variedades, nem fecha a questão global do caso \(\Delta=0\).

## Referências cotejadas

- R. Strebel, “Explicit resolutions for the binary polyhedral groups and for other central extensions of the triangle groups”, *Commentarii Mathematici Helvetici* **58** (1983), 433–452. DOI: [10.5169/seals-44608](https://doi.org/10.5169/seals-44608). Fonte para apresentações de extensões centrais de grupos triangulares, quocientes triangulares e grupos binários.
- L. Nicolaescu, “Seiberg-Witten invariants of lens spaces”, *Canadian Journal of Mathematics* **53** (2001), no. 4, 780–808. DOI: [10.4153/CJM-2001-032-7](https://doi.org/10.4153/CJM-2001-032-7). Explicita a convenção de invariantes normalizados e o número racional de Euler \(b-\sum\beta_i/\alpha_i\), observando que outras fontes podem usar sinal oposto.
- B. Feng, A. Hanany, Y.-H. He e N. Prezas, “Discrete Torsion, Non-Abelian Orbifolds and the Schur Multiplier”, *Journal of High Energy Physics* **2001** (01), 033. DOI: [10.1088/1126-6708/2001/01/033](https://doi.org/10.1088/1126-6708/2001/01/033). Seção 3.1: multiplicador de Schur trivial para subgrupos finitos discretos de \(SU(2)\).

## Próxima etapa

Etapa 559: auditoria das ações de automorfismos nas extensões centrais, incluindo a distinção entre equivalência de extensões com núcleo identificado, equivalência após automorfismo do núcleo e isomorfismo abstrato dos grupos totais. Revisar especialmente os argumentos de suficiência das Etapas 548–551 e a passagem para o teorema global da Etapa 552.

## Homologação

CI aprovada: execução `49625062786`, job `verify` concluído com `success`. A execução verificou novamente o script uniforme da Etapa 546 e o novo verificador de normalização Seifert, forma de Smith, ordem da fibra, cohomologia e sobrejetividade das coordenadas.
