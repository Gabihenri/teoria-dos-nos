# Auditoria da Figura 5 e da ação de inclinações — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** convenção matricial e alcance do resultado publicados esclarecidos; ação específica em \(s_{2n}(0)\) ainda não provada.

## 1. Fonte primária e leitura da Figura 5

Kotelskiy–Lidman–Moore–Watson–Zibrowius, *Cosmetic operations and Khovanov multicurves*, Mathematische Annalen 389 (2024), §2, Definition 2.4 e Figura 5.

A legenda da Figura 5 afirma explicitamente que \(r_n(0)\) é invariante pelo Dehn twist que intercambia os dois punctures inferiores. Ela não afirma a mesma coisa sobre \(s_{2n}(0)\).

A Definition 2.4 define as curvas \(r_n(0)\) e \(s_{2n}(0)\) por seus lifts na Figura 5(d). Para \(p/q\in\mathbb QP^1\), define
\[
r_n(p/q)=
\begin{pmatrix}q&r\\p&s\end{pmatrix}r_n(0),\qquad
s_{2n}(p/q)=
\begin{pmatrix}q&r\\p&s\end{pmatrix}s_{2n}(0),
\]
com \(qs-pr=1\). A matriz leva a direção horizontal à inclinação \(p/q\).

## 2. Ação do estabilizador da inclinação zero

Uma matriz de \(SL(2,\mathbb Z)\) que fixa a direção horizontal (vetores-coluna) tem a forma
\[
A_k=\begin{pmatrix}1&k\\0&1\end{pmatrix}
\quad\text{ou, em }PSL(2,\mathbb Z),\text{ sua classe.}
\]
Logo \(D_0=A_2\) pertence ao estabilizador da inclinação zero. Isso significa que a ação induzida na reta de inclinação zero não altera o parâmetro \(p/q=0\). Não significa que toda curva de inclinação zero seja fixada: o estabilizador pode agir não trivialmente na fibra de curvas de mesmo slope, alterando comprimento, tipo, localização ou dados de imersão.

A afirmação publicada sobre \(r_n(0)\) é uma informação geométrica adicional, não uma consequência automática da inclinação. A ausência de afirmação correspondente sobre \(s_{2n}(0)\) impede concluir invariância para a família especial.

## 3. Cuidado com o twist geométrico

O artigo descreve o twist geometricamente como o que intercambia os dois punctures inferiores. A matriz \(D_0\) é a representação de uma classe no modelo de inclinações somente depois de fixadas:
- a identificação do toro duplo com o plano de cobertura;
- a base ordenada de \(H_1(T^2)\);
- a convenção de vetores-coluna;
- o sentido positivo do Dehn twist.

A figura, isoladamente, não foi usada aqui para declarar que o twist dos punctures inferiores é exatamente \(D_0\) e não \(D_0^{-1}\) ou uma conjugada. A igualdade exige identificar o eixo e a base no desenho.

## 4. Consequência para \(s_{2n}(0)\)

O que se pode afirmar sem extrapolação:
1. \(D_0\) fixa o slope horizontal;
2. \(s_{2n}(0)\) pertence à família de slope zero;
3. logo a imagem por \(D_0\), se \(D_0\) representa o twist geométrico considerado, continua no conjunto de curvas de slope zero;
4. não se segue que a imagem seja isotópica a \(s_{2n}(0)\), nem que seja a mesma curva especial com o mesmo comprimento;
5. muito menos se segue igualdade bigraduada ou shift absoluto nulo.

A classificação de Theorem 2.5 distingue tipo racional/especial, slope, comprimento e shift bigraduado. Portanto, para decidir a igualdade da imagem, precisamos determinar ao menos tipo e comprimento após a ação; para a igualdade graduada, também o shift.

## 5. Próximo passo

Reconstruir a ação do twist na Figura 5(d) a partir do eixo que separa os punctures inferiores. Calcular a imagem de um lift fundamental de \(s_2(0)\) (caso \(n=1\)); comparar seus ramos e pontos de retorno com o lift original. Só depois generalizar para \(s_{2n}(0)\).

## Referências

1. Kotelskiy, A.; Lidman, T.; Moore, A. H.; Watson, L.; Zibrowius, C., *Cosmetic operations and Khovanov multicurves*, Mathematische Annalen 389 (2024), §2, Definition 2.4, Theorem 2.5 e Figura 5, DOI 10.1007/s00208-023-02697-5.
2. Kotelskiy, A.; Watson, L.; Zibrowius, C., *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), §§5–6.
