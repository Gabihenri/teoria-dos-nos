# Etapa 200 — Ponte de Quillen e classificação integral de \(G_5/G_6\) — 14/12/2026

## 1. Objetivo

A Etapa 199 determinou, por cálculo racional exato no ideal bilateral de Magnus até grau cinco, que a interseção do ideal inicial com a componente de Lie \(L_5(3)\) tem dimensão 18. Esta etapa identifica esse cálculo com o graduado racional da série central inferior e, em seguida, fecha a questão integral usando a rede primitiva da Etapa 196.

O resultado é específico para a apresentação Wirtinger reduzida dos anéis borromeanos e para as convenções já fixadas. Não é uma afirmação de novidade bibliográfica.

## 2. Apresentação e álgebra de grupo completada

Seja \(F=\langle m_1,m_2,m_3\rangle\) o grupo livre e seja \(N\) o fecho normal dos três relatores exatos \(R_1,R_2,R_3\) da Etapa 186. Então:
\[
G=\pi_1(S^3\setminus L_{\mathrm{Bor}})=F/N.
\]

Sobre \(\mathbb Q\), o anel de grupo \(\mathbb QF\) tem ideal de augmentação \(I_F\). Sua completude \(I_F\)-ádica é identificada pela expansão de Magnus com:
\[
\widehat{\mathbb QF}\cong
\mathbb Q\langle\!\langle X_1,X_2,X_3\rangle\!\rangle,
\qquad m_i\longmapsto 1+X_i.
\]
A imagem de \(m_i^{-1}\) é a série geométrica \(1-X_i+X_i^2-\cdots\).

O núcleo de \(\mathbb QF\to\mathbb QG\) é o ideal bilateral gerado por \(R_i-1\). Depois da completude, ele é o ideal bilateral fechado gerado por:
\[
f_i=E(R_i)-1.
\]
Portanto, o graduado associado à filtragem de augmentação é o quociente da álgebra tensorial por seu ideal inicial:
\[
\operatorname{gr}_I(\mathbb QG)
\cong
T_{\mathbb Q}(X_1,X_2,X_3)/J,
\]
onde \(J\) é o ideal homogêneo inicial do ideal bilateral fechado \((f_1,f_2,f_3)\).

Como cada \(f_i\) começa no grau três, a componente \(J_5\) só pode receber contribuições de \(u f_i v\) com \(|u|+|v|\leq2\). São exatamente os 102 multiplicadores bilaterais enumerados na Etapa 199. Logo, o cálculo daquela etapa é completo para a componente associativa de grau cinco; não depende de truncar uma lista arbitrária de conjugados.

## 3. Teorema de Quillen: passagem ao graduado da série central inferior

O teorema de Quillen identifica a álgebra de Lie de Malcev de \(G\) com os elementos primitivos da álgebra de grupo completada:
\[
\mathfrak m(G;\mathbb Q)
\cong
\operatorname{Prim}(\widehat{\mathbb QG}).
\]
Além disso, a aplicação natural induz um isomorfismo:
\[
\operatorname{gr}\mathfrak m(G;\mathbb Q)
\cong
\operatorname{gr}(G;\mathbb Q),
\qquad
\operatorname{gr}_n(G;\mathbb Q)
:=
(G_n/G_{n+1})\otimes\mathbb Q.
\]

A comultiplicação de Hopf preserva a filtragem de augmentação. Assim, o graduado é uma álgebra de Hopf graduada e, em característica zero, sua parte primitiva é a imagem da álgebra de Lie livre. O núcleo da aplicação:
\[
L_5(3;\mathbb Q)\longrightarrow
\operatorname{gr}_5(G;\mathbb Q)
\]
é precisamente:
\[
J_5\cap L_5(3;\mathbb Q).
\]

A Etapa 199 calculou:
\[
\dim_{\mathbb Q}J_5=54,\qquad
\dim_{\mathbb Q}L_5(3;\mathbb Q)=48,
\]
e posto 84 para a soma dos dois espaços no espaço associativo de dimensão \(3^5=243\). Portanto:
\[
\dim_{\mathbb Q}(J_5\cap L_5)=54+48-84=18.
\]
Segue que:
\[
\boxed{\dim_{\mathbb Q}\operatorname{gr}_5(G;\mathbb Q)=48-18=30.}
\]

Essa é a passagem correta do cálculo associativo de Magnus ao posto racional da quinta camada da série central inferior. Não se está identificando toda a álgebra associativa com a álgebra de Lie: toma-se a parte primitiva, ou equivalentemente a interseção com \(L_5\).

## 4. Controle integral: por que não há torção

A dimensão racional 30, isoladamente, não excluiria torção em \(G_5/G_6\). Para fechar a questão integral, usamos a rede de relações construída nas Etapas 196–197.

Seja \(\mathcal L_5(\mathbb Z)\) a componente de grau cinco da álgebra de Lie livre integral sobre \(m_1,m_2,m_3\). A base de Lyndon é uma base integral, e:
\[
\mathcal L_5(\mathbb Z)\cong\mathbb Z^{48}.
\]
A aplicação natural é sobrejetiva:
\[
\mathcal L_5(\mathbb Z)\twoheadrightarrow G_5/G_6.
\]
Denote seu núcleo por \(K\).

A rede candidata \(C\subset\mathcal L_5(\mathbb Z)\) é gerada pelos 24 vetores:
\[
[u_{ab},r_i],\qquad
[X_k,[X_j,r_i]],
\]
com \(u_{ab}=[X_a,X_b]\), \(ab\in\{12,13,23\}\), \(i\in\{1,2\}\) e \(j,k\in\{1,2,3\}\). Seu posto é 18.

### 4.1 Inclusão integral \(C\subseteq K\)

Cada gerador de \(C\) é o termo inicial de uma palavra do fecho normal \(N\):
\[
[[m_a,m_b],R_i]
\quad\longmapsto\quad
[[X_a,X_b],r_i],
\]
e
\[
[m_k,[m_j,R_i]]
\quad\longmapsto\quad
[X_k,[X_j,r_i]].
\]
Essas palavras pertencem a \(N\), pois \(R_i\in N\) e \(N\) é normal. Logo, seus termos iniciais são relações integrais do graduado e \(C\subseteq K\).

### 4.2 Primitividade da rede

A Etapa 196 identificou, na matriz integral \(48\times24\) dos geradores de \(C\), um menor \(18\times18\) de determinante \(+1\). As linhas são as coordenadas Lyndon:
\[
\begin{gathered}
11123,11132,11232,11233,11322,11323,\\
12123,12132,12313,12322,12323,12332,\\
12333,13132,13222,13223,13232,13233,
\end{gathered}
\]
e as colunas são \(0,1,\ldots,11,14,15,16,17,22,23\), na ordenação do script da Etapa 196.

Esse menor unimodular implica que \(C\) é uma sub-rede primitiva de \(\mathcal L_5(\mathbb Z)\):
\[
C=\mathcal L_5(\mathbb Z)\cap(C\otimes\mathbb Q).
\]

### 4.3 Igualdade com o núcleo integral

Pela parte racional já demonstrada:
\[
K\otimes\mathbb Q
=
J_5\cap L_5(3;\mathbb Q)
=
C\otimes\mathbb Q.
\]
Consequentemente, \(K\subseteq\mathcal L_5(\mathbb Z)\cap(C\otimes\mathbb Q)=C\). Junto com \(C\subseteq K\), obtemos:
\[
\boxed{K=C.}
\]

Portanto, o quociente integral é exatamente o quociente pela rede primitiva \(C\), e não apenas um grupo abeliano com posto racional 30:
\[
\boxed{G_5/G_6\cong\mathbb Z^{30}.}
\]

## 5. Conclusão

Para o grupo fundamental dos anéis borromeanos, com a apresentação e as convenções registradas nas Etapas 186–199, a quinta camada da série central inferior está classificada:
\[
\boxed{\operatorname{rank}(G_5/G_6)=30,\qquad
G_5/G_6\text{ é livre de torção}.}
\]

A prova combina três ingredientes distintos:
1. completamento bilateral exato do ideal de Magnus em grau cinco (Etapa 199);
2. teorema de Quillen para identificar a parte primitiva com o graduado racional da série central inferior;
3. inclusão integral dos geradores candidatos no núcleo e certificado unimodular para excluir uma rede maior de mesmo espaço racional.

Não concluímos nada sobre \(G_6/G_7\) ou sobre todos os graus superiores. A ausência de torção foi demonstrada somente para \(G_5/G_6\).

## 6. Referências

- D. G. Quillen, “On the associated graded ring of a group ring”, *Journal of Algebra* **10** (1968), 411–418. Teorema que relaciona o graduado do anel de grupo completado, os elementos primitivos e a álgebra de Lie de Malcev.
- H. Wang, *Resonance varieties, Chen ranks and formality properties of finitely generated groups*, tese de doutorado, Northeastern University, 2016, §3.2.1, especialmente equações (3.20)–(3.21), pp. 65–66. Exposição explícita da identificação de Quillen.
- C. Reutenauer, *Free Lie Algebras*, London Mathematical Society Monographs, 1993. Base integral de Lyndon e álgebra de Lie livre.
- Etapas 186, 194–199 deste diário e scripts associados. Apresentação Wirtinger, expansões de Magnus e certificados matriciais específicos.

Bibliografia de apoio, não uma afirmação de prioridade ou novidade do resultado.

## 7. Próxima etapa

Etapa 201 — auditoria independente do certificado integral: reconstruir o mapa \(\mathcal L_5(\mathbb Z)\to G_5/G_6\), verificar de forma independente os 24 levantamentos em palavras do fecho normal, conferir o menor unimodular e procurar uma apresentação explícita de 30 geradores para a quinta camada. Depois disso, avançar para peso seis sem extrapolar automaticamente os argumentos de peso cinco.
