# Etapa 201 — Auditoria dos levantamentos e base explícita de \(G_5/G_6\) — 14/12/2026

## 1. Objetivo

A Etapa 200 concluiu \(G_5/G_6\cong\mathbb Z^{30}\), combinando o completamento associativo de Magnus, a comparação racional de Quillen e a primitividade da rede integral. Nesta etapa fazemos uma verificação independente dos 24 levantamentos em palavras do fecho normal e extraímos uma base explícita de 30 classes.

O escopo continua sendo somente a quinta camada da série central inferior do grupo dos anéis borromeanos.

## 2. Levantamento efetivo dos 24 vetores

Usamos os relatores exatos:
\[
R_i=g_i m_i g_i^{-1}m_i^{-1},
\]
com os conjugadores da Etapa 186. Para cada \(a<b\) em \(\{1,2,3\}\) e \(i=1,2\), construímos:
\[
W_{ab,i}=[[m_a,m_b],R_i].
\]
São seis palavras.

Para \(j,k\in\{1,2,3\}\) e \(i=1,2\), construímos:
\[
V_{k,j,i}=[m_k,[m_j,R_i]].
\]
São dezoito palavras.

Todas pertencem ao fecho normal \(N\), pois \(R_i\in N\) e \(N\) é normal. Como os relatores têm ordem de Magnus três, as 24 palavras têm ordem pelo menos cinco. A expansão exata confirma que os graus zero a quatro desaparecem e que o termo de grau cinco é, respectivamente:
\[
E(W_{ab,i})^{(5)}=[[X_a,X_b],r_i],
\]
\[
E(V_{k,j,i})^{(5)}=[X_k,[X_j,r_i]].
\]
Aqui \(r_1=[X_1,[X_2,X_3]]\), \(r_2=[X_2,[X_3,X_1]]\), e o colchete associativo é \(AB-BA\).

O verificador reconstrói as palavras livres, calcula suas expansões de Magnus diretamente e compara todas as 24 partes homogêneas de grau cinco com os vetores de Lie.

## 3. Certificado matricial integral

Na base de Lyndon de comprimento cinco, a matriz dos 24 vetores tem:
\[
\operatorname{rank}_{\mathbb Q}M=18.
\]
O menor formado pelas colunas
\[
0,1,\ldots,11,14,15,16,17,22,23
\]
e pelas linhas Lyndon
\[
\begin{gathered}
11123,11132,11232,11233,11322,11323,\\
12123,12132,12313,12322,12323,12332,\\
12333,13132,13222,13223,13232,13233
\end{gathered}
\]
tem determinante:
\[
\boxed{\det M_*=+1.}
\]

A auditoria independente reproduziu o posto 18 e o determinante \(+1\). Isso confirma que a rede gerada pelos 24 levantamentos é primitiva em \(\mathcal L_5(\mathbb Z)\). Cada vetor é realizado por uma palavra concreta do fecho normal.

## 4. Base explícita de 30 classes

Como a projeção das 18 colunas independentes nas 18 coordenadas Lyndon listadas acima é unimodular, podemos eliminar integralmente essas 18 coordenadas. As 30 palavras Lyndon restantes fornecem uma base do quociente:
\[
G_5/G_6\cong\mathbb Z^{30}.
\]

Uma base explícita, na ordem lexicográfica, é:
\[
\boxed{
\begin{aligned}
&b_{11112},b_{11113},b_{11122},b_{11133},b_{11212},\\
&b_{11213},b_{11222},b_{11223},b_{11312},b_{11313},\\
&b_{11332},b_{11333},b_{12122},b_{12133},b_{12213},\\
&b_{12222},b_{12223},b_{12232},b_{12233},b_{13133},\\
&b_{13322},b_{13323},b_{13332},b_{13333},b_{22223},\\
&b_{22233},b_{22323},b_{22333},b_{23233},b_{23333}.
\end{aligned}}
\]
Aqui \(b_w\) denota o comutador padrão de Lyndon associado à palavra \(w\), e sua classe é tomada em \(G_5/G_6\).

A afirmação de que essas classes formam uma base, e não apenas um conjunto gerador, decorre do menor unimodular: a matriz de relações permite resolver as 18 coordenadas eliminadas com coeficientes inteiros, sem índice finito residual.

## 5. Verificação reproduzível

O script scripts/borromean_g5_lifts_and_basis_audit.py:
1. reconstrói os três relatores exatos da apresentação;
2. constrói as seis palavras \(W_{ab,i}\) e as dezoito palavras \(V_{k,j,i}\);
3. calcula suas expansões de Magnus até grau cinco;
4. verifica o cancelamento dos graus inferiores;
5. compara, coordenada por coordenada, os 24 termos líderes com os 24 vetores candidatos;
6. reconstrói a matriz na base de Lyndon;
7. verifica posto 18 e determinante \(+1\);
8. imprime as 30 palavras de Lyndon sobreviventes.

A aritmética é inteira/racional exata, sem ponto flutuante. O script importa as rotinas elementares de álgebra livre já auditadas em borromean_g5_candidate_module.py, mas reconstrói independentemente as palavras de grupo e suas expansões.

## 6. Resultado consolidado

A Etapa 201 fecha a apresentação explícita da quinta camada:
- 24 palavras do fecho normal produzem os 24 vetores de relação;
- o submódulo de relações tem posto 18;
- o certificado unimodular exclui torção;
- as 30 classes Lyndon listadas acima formam uma base integral.

Portanto:
\[
\boxed{G_5/G_6\cong\mathbb Z^{30}.}
\]

Não inferimos a estrutura de \(G_6/G_7\) a partir desse padrão. A próxima etapa inicia um cálculo novo em peso seis, começando pela dimensão livre e pela enumeração de todas as consequências bilaterais que podem contribuir nesse grau.

## 7. Próxima etapa

Etapa 202 — iniciar a camada de peso seis: calcular \(\dim L_6(3)\), enumerar os multiplicadores bilaterais que contribuem até grau seis e construir o espaço inicial associativo filtrado. Não concluir o quociente de grupo antes de repetir a comparação racional e a auditoria integral.
