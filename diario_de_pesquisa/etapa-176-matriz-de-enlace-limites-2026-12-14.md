# Etapa 176 — Matriz de enlace e limites do número de enlace — 14/12/2026

## 1. Objetivo

Generalizar o número de enlace para enlaces com várias componentes, explicitar o comportamento da matriz sob mudanças de orientação e ordenação e demonstrar que os números de enlace par a par não classificam todos os enlaces.

## 2. Matriz de enlace

Seja \(L=K_1\cup\cdots\cup K_m\) um enlace orientado cujas componentes estão ordenadas. Definimos a matriz de enlace (não enquadrada)
\[
\Lambda(L)=(\lambda_{ij})_{1\leq i,j\leq m},\qquad
\lambda_{ij}=
\begin{cases}
\operatorname{lk}(K_i,K_j),&i\ne j,\\
0,&i=j.
\end{cases}
\]
A matriz é simétrica e inteira, pois \(\operatorname{lk}(K_i,K_j)=\operatorname{lk}(K_j,K_i)\in\mathbb Z\).

A diagonal nula é uma convenção para enlaces não enquadrados. Em matrizes de enlaces enquadrados, a diagonal pode registrar os números de framing; não se deve confundir esses dois objetos.

## 3. Dependência da ordenação e das orientações

A matriz é um invariante do enlace orientado e ordenado: uma isotopia que preserva as etiquetas das componentes e suas orientações preserva todas as entradas.

- Se reordenamos as componentes por uma permutação representada por \(P\), a matriz passa a \(P^{T}\Lambda P\).
- Se invertemos a orientação de \(K_i\), todos os números de enlace envolvendo \(K_i\) mudam de sinal. Na matriz, isso equivale a multiplicar a linha \(i\) e a coluna \(i\) por \(-1\).
- Inverter simultaneamente as orientações de todas as componentes não altera a matriz, pois cada entrada fora da diagonal envolve duas componentes e recebe dois fatores \(-1\).

Portanto, ao comparar enlaces sem etiquetas ou sem orientações fixadas, não se deve exigir igualdade literal das matrizes: é necessário permitir as permutações simultâneas de linhas e colunas e as mudanças de sinal correspondentes às reversões de orientação.

## 4. Exemplo: três componentes

Para \(L=K_1\cup K_2\cup K_3\), a matriz tem a forma
\[
\Lambda(L)=
\begin{pmatrix}
0 & \ell_{12} & \ell_{13}\\
\ell_{12} & 0 & \ell_{23}\\
\ell_{13} & \ell_{23} & 0
\end{pmatrix},
\qquad
\ell_{ij}=\operatorname{lk}(K_i,K_j).
\]
Ela registra os três números de enlace par a par. O número de enlace total, às vezes usado na literatura, é apenas a soma
\[
\operatorname{TLK}(L)=\sum_{1\leq i<j\leq 3}\ell_{ij}.
\]
Para \(m\) componentes, a soma correspondente tem \(\binom m2\) parcelas. Essa soma perde informação em relação à matriz: diferentes coleções de números par a par podem ter a mesma soma. Por isso, neste estudo, a matriz será preferida ao escalar total quando o objetivo for registrar todas as ligações par a par.

## 5. Contraexemplo à suficiência da matriz: anéis borromeanos

Os anéis borromeanos formam um enlace de três componentes com a propriedade de que, ao remover qualquer componente, as duas componentes restantes ficam separadas por isotopia. Em particular, cada subenlace de duas componentes é um unlink e, portanto,
\[
\operatorname{lk}(K_1,K_2)=
\operatorname{lk}(K_1,K_3)=
\operatorname{lk}(K_2,K_3)=0.
\]
Assim,
\[
\Lambda(B)=
\begin{pmatrix}
0&0&0\\
0&0&0\\
0&0&0
\end{pmatrix}.
\]
A matriz do enlace trivial de três componentes \(U_3\) é exatamente a mesma:
\[
\Lambda(U_3)=
\begin{pmatrix}
0&0&0\\
0&0&0\\
0&0&0
\end{pmatrix}.
\]

Entretanto, os anéis borromeanos não são isotópicos ao unlink: as três componentes estão ligadas coletivamente, embora nenhum par esteja ligado isoladamente. Isso demonstra que a matriz de enlace não é um invariante completo.

Uma ferramenta de ordem superior que distingue esses exemplos é o invariante triplo de Milnor \(\bar\mu(123)\), que para os anéis borromeanos vale \(\pm1\) (com sinal dependente das convenções de orientação e ordenação) e para o unlink vale zero. Não calculamos esse invariante nesta etapa; ele será apenas uma indicação de como a teoria ultrapassa a informação par a par.

## 6. O que a matriz permite concluir

- Se algum elemento fora da diagonal é não nulo, o enlace não pode ser o unlink: o par correspondente não pode ser separado por isotopia.
- Se a matriz é nula, não podemos concluir que o enlace é trivial ou que suas componentes podem ser separadas simultaneamente.
- Se duas matrizes diferem mesmo após as transformações admissíveis de etiquetas e orientações, os enlaces orientados/ordenados correspondentes não podem ser equivalentes sob essas convenções.
- Se as matrizes coincidem, isso é apenas compatibilidade com a equivalência, não uma prova dela.

A matriz é, portanto, um invariante útil e computável, mas incompleto.

## 7. Classificação

- **Definição estabelecida:** matriz simétrica de números de enlace par a par, com diagonal zero para enlaces não enquadrados.
- **Transformações:** permutação de componentes e reversão de orientação explicitadas.
- **Exemplo calculado:** matriz nula para o unlink de três componentes e para os anéis borromeanos.
- **Limitação demonstrada:** igualdade da matriz não implica equivalência dos enlaces.
- **Invariante superior mencionado:** \(\bar\mu(123)\), sem cálculo nesta etapa.
- **Originalidade/prioridade:** nenhuma reivindicação; resultados clássicos.
- **Bibliografia:** preliminar e não exaustiva.

## 8. Referências

- L. Traldi e M. Sakuma, “Linking Numbers and the Groups of Links”, *Mathematics Seminar Notes* 11 (1983), 119–132. Trata enlaces orientados e ordenados e números de enlace par a par. https://da.lib.kobe-u.ac.jp/da/kernel/0100489672/0100489672.pdf
- J. Roberts, *Knots*, seção 3.1, especialmente os exercícios sobre enlaces Brunnianos, números de enlace par a par e número de enlace total. https://mathweb.ucsd.edu/~justin/Papers/knotes.pdf
- D. DeTurck, H. Gluck, R. Komendarczyk, P. Melvin, C. Shonkwiler e D. Shea Vela-Vick, “Triple Linking Numbers, Ambiguous Hopf Invariants and Integral Formulas for Three-Component Links”. Apresenta o invariante triplo de Milnor e os anéis borromeanos com números de enlace par a par nulos. https://www.math.colostate.edu/~clayton/research/papers/TripleLinking.pdf
- Notas de curso da Université de Nantes, capítulo 4, exercício 4.3.5, sobre os anéis borromeanos e seus números de enlace par a par. https://www.math.sciences.univ-nantes.fr/~golla/docs/courses/notes_0401.pdf

Bibliografia preliminar e não exaustiva.

## 9. Próxima etapa

Etapa 177 — Enlaces Brunnianos e invariante triplo de Milnor: definição conceitual, interpretação geométrica e cálculo para os anéis borromeanos, com cuidado para separar link-homotopia de isotopia ambiente.
