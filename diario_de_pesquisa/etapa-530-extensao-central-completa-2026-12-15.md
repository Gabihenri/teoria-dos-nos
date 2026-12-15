# Etapa 530 — extensão central completa e teste de cisão — 15/12/2026

## Objetivo

Estudar a extensão central
\[
1\longrightarrow C_{|p|}=\langle h^2\rangle
\longrightarrow G=\pi_1(M_{p/q})
\longrightarrow B_\Delta
\longrightarrow1,
\]
em que \(B_\Delta\) é o grupo binário poliédrico da etapa 529. A pergunta é se a extensão cinde, isto é, se \(G\cong C_{|p|}\times B_\Delta\).

## Apresentação integral para a extensão

Use \(x_1=a\), \(x_2=b^{-1}\), \(x_3=(x_1x_2)^{-1}\), e escreva \(p-6q=s\Delta\), \(s=\pm1\). Na apresentação integral:
\[
x_1^2=h,\qquad x_2^3=h^{-1},\qquad x_3^\Delta=h^{sq},\qquad h^{2|p|}=1.
\]
O subgrupo \(\langle h^2\rangle\) tem ordem \(|p|\), e o quociente por ele é \(B_\Delta\).

Eliminando \(x_3\), a abelianização tem geradores \(x_1,x_2,h\) e matriz de relações
\[
R=
\begin{pmatrix}
2&0&-1\\
0&3&1\\
-\Delta&-\Delta&-sq
\end{pmatrix}.
\]
Seu determinante é
\[
\det R=-6sq-\Delta=-s(6q+s\Delta)=-sp,
\]
logo \(|\det R|=|p|\). O cálculo de Smith fornece
\[
\operatorname{SNF}(R)=\operatorname{diag}(1,1,|p|),
\qquad G_{\rm ab}\cong C_{|p|}.
\]
A relação \(h^{2|p|}=1\) é redundante na abelianização determinada pelas três relações acima, pois o grupo abeliano já tem ordem \(|p|\).

## Teste de cisão

Se a extensão fosse cindida, teríamos \(G\cong C_{|p|}\times B_\Delta\), e portanto
\[
G_{\rm ab}\cong C_{|p|}\times (B_\Delta)_{\rm ab}.
\]
Os grupos binários envolvidos têm abelianizações:
\[
(B_2)_{\rm ab}\cong C_4,\quad
(B_3)_{\rm ab}\cong C_3,\quad
(B_4)_{\rm ab}\cong C_2,\quad
(B_5)_{\rm ab}=0.
\]
Assim, para \(\Delta=2,3,4\), o produto direto teria abelianização estritamente maior que \(C_{|p|}\). A extensão não cinde nesses três casos.

Para \(\Delta=5\), \(B_5=2I\), o grupo binário icosaédrico, é superperfeito: \(H_1(2I;\mathbb Z)=H_2(2I;\mathbb Z)=0\). Pela fórmula dos coeficientes universais para cohomologia de grupos,
\[
H^2(2I;C_{|p|})=0.
\]
Como a ação sobre o núcleo é trivial (a extensão é central), toda extensão central por \(C_{|p|}\) cinde. Portanto,
\[
\boxed{G\cong C_{|p|}\times 2I\quad(\Delta=5).}
\]
Além disso, para \(\Delta=5\), \(p=6q\pm5\) é ímpar; o centro \(C_{|p|}\times C_2\) é cíclico de ordem \(2|p|\), em concordância com a etapa 528.

## Conclusões

\[
\boxed{
\begin{array}{c|c}
\Delta&\text{Extensão por }C_{|p|}\\ \hline
2&\text{não cinde}\\
3&\text{não cinde}\\
4&\text{não cinde}\\
5&\text{cinde; }G\cong C_{|p|}\times 2I
\end{array}}
\]
Para \(\Delta=2,3,4\), a classe não nula da extensão ainda não foi identificada como elemento específico de \(H^2(B_\Delta;C_{|p|})\). A etapa demonstra a não cisão, não a classificação completa dessas classes.

## Verificação computacional

O script usa a forma normal de Smith exata da matriz inteira \(R\) para inclinações primitivas em uma faixa simétrica de \(q\). Verifica \(\operatorname{SNF}(R)=\operatorname{diag}(1,1,|p|)\), o determinante e os dados de abelianização usados na obstrução à cisão. A conclusão para \(\Delta=5\) usa o teorema topológico-algébrico de superperfeição de \(2I\), não uma inferência numérica do script.

## Referências preliminares

- K. S. Brown, *Cohomology of Groups*, para extensões centrais, \(H^2\) e coeficientes universais.
- P. Orlik, *Seifert Manifolds*, para apresentações de grupos de Seifert.
- J. Hempel, *3-Manifolds*, para grupos fundamentais de variedades de Seifert.
- J. H. Conway e D. A. Smith, *On Quaternions and Octonions*, para grupos binários poliédricos.

Conferir edições, páginas e convenções antes de citação formal. Não há alegação de originalidade.

## Homologação

Aguardar CI.
