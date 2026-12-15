# Etapa 197 — Núcleo de syzygies da família candidata — 14/12/2026

## 1. Objetivo

A Etapa 196 construiu 24 vetores candidatos de peso cinco em uma matriz \(48\times24\), de posto racional 18. Nesta etapa determinamos explicitamente o núcleo dessa aplicação linear e identificamos a origem das seis dependências.

A análise é feita na álgebra de Lie livre sobre \(\mathbb Z\), com ordem \(1<2<3\) e colchete \([A,B]=AB-BA\).

## 2. Ordenação dos 24 geradores

Escrevemos:
\[
u_{12}=[X_1,X_2],\quad u_{13}=[X_1,X_3],\quad
u_{23}=[X_2,X_3],
\]
\[
r_1=[X_1,[X_2,X_3]],\qquad
r_2=[X_2,[X_3,X_1]],
\]
e \(s_{j,i}=[X_j,r_i]\).

A lista de colunas da matriz da Etapa 196 é:
- colunas 0–5: \([u_{12},r_1],[u_{12},r_2],[u_{13},r_1],[u_{13},r_2],[u_{23},r_1],[u_{23},r_2]\);
- colunas 6–11: \([X_1,s_{1,1}],[X_1,s_{1,2}],[X_1,s_{2,1}],[X_1,s_{2,2}],[X_1,s_{3,1}],[X_1,s_{3,2}]\);
- colunas 12–17: os mesmos seis \(s_{j,i}\), agora colcheteados por \(X_2\);
- colunas 18–23: os mesmos seis \(s_{j,i}\), agora colcheteados por \(X_3\).

## 3. As seis syzygies

O núcleo é gerado pelas seis relações seguintes, com índices de coluna começando em zero:
\[
\begin{aligned}
c_0-c_8+c_{12}&=0,\\
c_1-c_9+c_{13}&=0,\\
c_2-c_{10}+c_{18}&=0,\\
c_3-c_{11}+c_{19}&=0,\\
c_4-c_{16}+c_{20}&=0,\\
c_5-c_{17}+c_{21}&=0.
\end{aligned}
\]
Cada uma é uma identidade de Jacobi. Em forma uniforme, para \(1\leq a<b\leq3\) e \(i\in\{1,2\}\):
\[
\boxed{
[[X_a,X_b],r_i]
-[X_a,[X_b,r_i]]
+[X_b,[X_a,r_i]]=0.
}
\]

As seis syzygies são linearmente independentes: cada uma contém exatamente uma das seis colunas iniciais \(c_0,\ldots,c_5\), ausente nas outras cinco.

## 4. Completude do núcleo da matriz

A matriz tem 24 colunas e posto racional 18, conforme a eliminação exata da Etapa 196. Pelo teorema posto-nulidade:
\[
\dim_{\mathbb Q}\ker M=24-18=6.
\]
As seis identidades acima são independentes e pertencem ao núcleo. Portanto, formam uma base racional do núcleo.

Mais fortemente, a Etapa 196 exibiu um menor \(18\times18\) de determinante \(1\). Isso garante que a imagem inteira da matriz é uma rede primitiva. As seis relações de Jacobi têm coeficientes inteiros e são primitivas; a eliminação inteira do script confirma que elas geram o núcleo integral, não apenas seu espaço vetorial racional.

Assim, para a família específica de 24 colunas, a descrição do núcleo está completa.

## 5. O que isso resolve — e o que não resolve

Está resolvido:
- o posto da família candidata é 18;
- seu núcleo tem posto seis;
- as seis dependências são precisamente as identidades de Jacobi indicadas;
- não há uma sétima syzygy linear entre esses 24 vetores;
- a relação explícita \(Q^{(5)}\) da Etapa 195 está no módulo gerado por eles, conforme a Etapa 196.

Não está resolvido:
- se toda relação inicial de peso cinco do fecho normal aparece nesse módulo;
- se há syzygies filtradas entre os relatores exatos cujos termos iniciais se cancelam e cujo levantamento produz uma nova direção de peso cinco;
- se a apresentação filtrada é standard no grau cinco.

A distinção é essencial. O núcleo da matriz de termos homogêneos é uma coisa; as relações entre os relatores exatos, com seus termos de ordens superiores, constituem outro problema. A análise linear atual não autoriza identificar os dois.

## 6. Verificação computacional

O script \`scripts/borromean_g5_syzygies.py\`:
1. reconstrói as 24 colunas em coordenadas da base de Lyndon de grau cinco;
2. verifica o posto 18 por eliminação racional exata;
3. constrói as seis syzygies de Jacobi;
4. verifica que cada combinação das colunas é exatamente zero nas 48 coordenadas;
5. verifica independência das seis syzygies;
6. verifica o menor unimodular de ordem 18 da Etapa 196.

A verificação é reprodutível com a biblioteca padrão do Python. O script não usa aproximações numéricas.

## 7. Conclusão

A syzygy module da família homogênea candidata está completamente determinada: é gerada pelas seis identidades de Jacobi. Isso não prova a completude do ideal inicial filtrado dos relatores exatos.

Portanto, \(G_5/G_6\) continua sem classificação nesta etapa.

## 8. Próxima etapa

Etapa 198 — estudar as syzygies filtradas dos relatores exatos \(R_1,R_2,R_3\), não apenas dos termos líderes \(r_1,r_2,r_3\). O foco será construir e testar levantamentos explícitos das identidades de Jacobi e verificar se todos os resíduos de peso cinco são absorvidos pelo módulo candidato.
