# Etapa 184 — Auditoria das três longitudes e dos sinais cíclicos — 14/12/2026

## 1. Questão

A Etapa 183 utilizou as classes cíclicas
\[
\ell_1\equiv[m_2,m_3],\quad
\ell_2\equiv[m_3,m_1],\quad
\ell_3\equiv[m_1,m_2]\pmod{F_3}
\]
para obter as relações de peso três. Nesta etapa, auditamos a justificativa para as três classes, a coerência dos sinais e o papel do basamento.

Atenção: uma simetria visual do diagrama não é, por si só, uma prova de que as palavras das longitudes se transformam ciclicamente. É necessário usar a teoria dos invariantes de Milnor e distinguir palavras de longitude de palavras auxiliares de superfícies.

## 2. O que a longitude mede

Para componentes ordenadas e orientadas \(K_1,K_2,K_3\), o invariante \(\bar\mu(123)\) é o coeficiente de \(X_1X_2\) na expansão de Magnus da longitude da terceira componente, reduzido pela indeterminação gerada pelos números de enlace de ordem inferior.

No caso dos borromeanos,
\[
\operatorname{lk}(K_i,K_j)=0\quad(i\ne j).
\]
Logo, a indeterminação \(\Delta(123)\) é zero e o invariante triplo é um inteiro.

Mellor–Melvin explicitam que, para índices distintos, os invariantes triplos são antissimétricos sob permutações dos índices. Como uma permutação cíclica de três elementos é par,
\[
\bar\mu(123)=\bar\mu(231)=\bar\mu(312).
\]
Com a convenção de sinal estabelecida nas etapas anteriores, o valor é \(+1\). Portanto, os três coeficientes cíclicos relevantes das longitudes preferidas têm o mesmo valor, desde que se mantenham as componentes ordenadas, orientadas e os meridianos preferidos coerentes.

A conclusão decorre da simetria cíclica do invariante de Milnor, não de uma rotação informal do desenho.

## 3. Distinção essencial: clasp-words não são automaticamente longitudes

No exemplo dos borromeanos de Mellor–Melvin, os autores escolhem superfícies de Seifert e pontos-base e obtêm as palavras auxiliares
\[
w_i=1,\qquad w_j=kk^{-1}=1,\qquad
w_k=iji^{-1}j^{-1}.
\]
Eles definem coeficientes \(e_{ijk},e_{jki},e_{kij}\) a partir dessas palavras e calculam
\[
m_{ijk}=e_{ijk}+e_{jki}+e_{kij}=1.
\]

Essas palavras são *clasp-words*: registram a ordem das interseções das componentes com as superfícies de Seifert. O artigo não as identifica, nesse exemplo, termo a termo com as três longitudes no grupo do complemento.

Portanto:
- o exemplo geométrico confirma o valor do invariante triplo;
- não fornece, sozinho, as três palavras exatas de longitude;
- não deve ser usado como prova literal das três congruências de longitude da Etapa 183.

Essa distinção corrige uma possível leitura excessiva da comparação feita na Etapa 181.

## 4. Classes líderes das três longitudes

A definição por expansão de Magnus e a antissimetria/ciclicidade dos invariantes, combinadas com o fato de os números de enlace inferiores serem nulos, dão os coeficientes cíclicos:
\[
\begin{aligned}
[X_2X_3]E(\lambda_1)&=+1,\\
[X_3X_1]E(\lambda_2)&=+1,\\
[X_1X_2]E(\lambda_3)&=+1.
\end{aligned}
\]
Como cada longitude tem termo constante 1 e não possui termos de grau um, sua parte homogênea de grau dois é antissimétrica. Assim:
\[
\begin{aligned}
E(\lambda_1)&=1+X_2X_3-X_3X_2+O(3),\\
E(\lambda_2)&=1+X_3X_1-X_1X_3+O(3),\\
E(\lambda_3)&=1+X_1X_2-X_2X_1+O(3).
\end{aligned}
\]
Consequentemente, no quociente de classe dois:
\[
\begin{aligned}
\lambda_1&\equiv[m_2,m_3]\pmod{F_3},\\
\lambda_2&\equiv[m_3,m_1]\pmod{F_3},\\
\lambda_3&\equiv[m_1,m_2]\pmod{F_3}.
\end{aligned}
\]
As congruências são sobre classes no quociente nilpotente, não igualdades de palavras exatas no grupo livre.

## 5. Sinais das relações de peso três

Com o comutador de grupo
\[
[x,y]=xyx^{-1}y^{-1}
\]
e o comutador de Lie
\[
[A,B]=AB-BA,
\]
o termo líder de \([m_i,\lambda_i]\) é \([X_i,L_i]\), em que \(L_i\) é o termo de grau dois da longitude.

Logo:
\[
\begin{aligned}
r_1&=[X_1,[X_2,X_3]],\\
r_2&=[X_2,[X_3,X_1]],\\
r_3&=[X_3,[X_1,X_2]].
\end{aligned}
\]
A identidade de Jacobi dá
\[
r_1+r_2+r_3=0.
\]
A orientação dos colchetes foi conferida: inverter a ordem interna de um colchete muda seu sinal; as expressões acima usam a ordem cíclica compatível com os coeficientes \(+1\) das três longitudes.

## 6. Basamento e o que ainda não foi calculado

A escolha de caminhos de basamento e meridianos pode alterar representantes de palavras de longitude por conjugação. Para os coeficientes triplos dos borromeanos, a indeterminação de ordem inferior é zero; o invariante não muda com essa ambiguidade. Isso não torna uma palavra exata de longitude independente do basamento.

Não foram calculadas nesta etapa as palavras completas \(\lambda_1,\lambda_2,\lambda_3\) em uma apresentação de Wirtinger única, com todos os caminhos de basamento explicitamente desenhados. As congruências apresentadas são afirmações no quociente \(F/F_3\), sustentadas pelos coeficientes de Milnor. Uma derivação diagramática integral exigirá fixar um diagrama rotulado e acompanhar cada arco e cada caminho.

## 7. Auditoria da Etapa 183

| Afirmação | Estado após esta auditoria |
|---|---|
| Os três coeficientes cíclicos do invariante triplo coincidem | Verificado pela antissimetria de \(\bar\mu\) e pela paridade das permutações cíclicas |
| O valor dos coeficientes é \(+1\) nas convenções adotadas | Compatível com a longitude da Etapa 179 e com o cálculo geométrico independente |
| As três classes líderes de longitude são os comutadores cíclicos indicados | Justificado no quociente \(F/F_3\) pelos coeficientes de Magnus |
| As três palavras exatas de longitude são conhecidas | Não; requer derivação de Wirtinger componente a componente |
| As clasp-words do exemplo de Mellor–Melvin são as três longitudes | Não; são palavras auxiliares de interseção de superfícies |
| As três relações de peso três são compatíveis com Jacobi | Verificado; a soma cíclica é zero |

## 8. Consequência para o posto da camada de grau três

Com as três classes líderes justificadas no quociente de classe dois, as relações de peso três usadas na Etapa 183 são as corretas:
\[
r_1,r_2,r_3,\qquad r_1+r_2+r_3=0.
\]
A parte homogênea de grau três da álgebra de Lie livre em três geradores tem posto oito. As relações têm posto dois, logo o posto do quociente graduado é seis, sob a apresentação nilpotente de Milnor adotada:
\[
\operatorname{rank}(G_3/G_4)=6.
\]
A conclusão continua condicionada à apresentação nilpotente e às classes de longitude descritas; não é uma classificação do grupo completo.

## 9. Referências

- B. Mellor e P. Melvin, “A geometric interpretation of Milnor’s triple linking numbers”, *Algebraic & Geometric Topology* 3 (2003), 557–568. Em especial, pp. 557–558 para definição por longitudes, expansão de Magnus e antissimetria; pp. 560–561 para clasp-words e o exemplo dos borromeanos. https://doi.org/10.2140/agt.2003.3.557
- C. W. Davis, M. Nagel, P. Orson e M. Powell, “Surface Systems and Triple Linking Numbers”, *Indiana University Mathematics Journal* 69 (2020), 2505–2546. Em especial, Teorema 1.1 para a relação entre invariantes triplos e quocientes da série central inferior com meridianos e longitudes. https://www.maths.gla.ac.uk/~mpowell/Milnor-invariants-pub.pdf
- J.-B. Meilhan, “Linking number and Milnor invariants”, arXiv:1812.03319. https://arxiv.org/abs/1812.03319
- J. Milnor, “Isotopy of links”, em *Algebraic Geometry and Topology: A Symposium in Honor of S. Lefschetz*, Princeton University Press (1957), 280–306.

Bibliografia preliminar e não exaustiva.

## 10. Próxima etapa

Etapa 185 — construir uma apresentação diagramática comum, com arcos, meridianos, orientações e caminhos de basamento explicitados, e tentar derivar as três longitudes completas. Se a informação gráfica disponível não for suficiente para uma derivação verificável, registrar precisamente o dado que falta, sem inferir palavras por simetria.
