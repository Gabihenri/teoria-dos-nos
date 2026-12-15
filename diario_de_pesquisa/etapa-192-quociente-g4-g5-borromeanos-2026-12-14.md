# Etapa 192 — O quociente G₄/G₅ dos borromeanos — 14/12/2026

## 1. Objetivo e convenções

Determinamos a camada seguinte da série central inferior:
\[
G_1=G,\quad G_{q+1}=[G,G_q],\qquad G_4/G_5.
\]
Mantemos a convenção de grupo \([x,y]=xyx^{-1}y^{-1}\) e o colchete da álgebra de Lie associada \([A,B]=AB-BA\).

Usamos a apresentação reduzida da Etapa 186:
\[
R_i=g_i m_i g_i^{-1}m_i^{-1}=1,
\]
com
\[
\begin{aligned}
g_1&=m_2m_3^{-1}m_2^{-1}m_3,\\
g_2&=m_3m_1^{-1}m_3^{-1}m_1,\\
g_3&=m_1m_2^{-1}m_1^{-1}m_2.
\end{aligned}
\]
Os termos iniciais de Magnus de grau três são:
\[
r_1=[X_1,[X_2,X_3]],\quad
r_2=[X_2,[X_3,X_1]],\quad
r_3=[X_3,[X_1,X_2]],
\]
e Jacobi dá \(r_1+r_2+r_3=0\).

## 2. Dimensão livre no grau quatro

Pelo teorema de Witt:
\[
\operatorname{rank}L_4(3)=\frac{3^4-3^2}{4}=18.
\]
Para a ordem \(1<2<3\), as 18 palavras de Lyndon de comprimento quatro são:
\[
\begin{gathered}
1112,\ 1113,\ 1122,\ 1123,\ 1132,\ 1133,\\
1213,\ 1222,\ 1223,\ 1232,\ 1233,\ 1322,\\
1323,\ 1332,\ 1333,\ 2223,\ 2233,\ 2333.
\end{gathered}
\]
Escrevemos \(b_w\) para o bracketing padrão de Lyndon associado à palavra \(w\).

## 3. Relações de peso quatro

Como os relatores líderes têm peso três, suas conjugações pelos meridianos fornecem, no grau quatro, os colchetes \([X_j,r_i]\). Como \(r_3=-r_1-r_2\), bastam seis vetores:
\[
[X_1,r_1],\ [X_1,r_2],\
[X_2,r_1],\ [X_2,r_2],\
[X_3,r_1],\ [X_3,r_2].
\]
Na base de Lyndon de grau quatro, suas expressões são:
\[
\begin{aligned}
[X_1,r_1]&=b_{1123},\\
[X_1,r_2]&=b_{1132},\\
[X_2,r_1]&=-b_{1232},\\
[X_2,r_2]&=-b_{1322},\\
[X_3,r_1]&=-b_{1233}-b_{1323},\\
[X_3,r_2]&=-b_{1323}-b_{1332}.
\end{aligned}
\]
A matriz de coordenadas tem posto seis. O menor formado pelas linhas \(1123,1132,1232,1322,1323,1332\) tem determinante \(+1\). Portanto, a rede de relações é primitiva: não há torção no quociente integral.

As seis relações permitem eliminar \(b_{1123},b_{1132},b_{1232},b_{1322},b_{1323},b_{1332}\), usando as duas últimas para expressar as classes correspondentes em função de \(b_{1233}\). Uma base livre do quociente pode ser escolhida como:
\[
\boxed{
b_{1112},b_{1113},b_{1122},b_{1133},
b_{1213},b_{1222},b_{1223},b_{1233},
b_{1333},b_{2223},b_{2233},b_{2333}.
}
\]

## 4. Auditoria da relação de Jacobi em grau quatro

Há uma dependência entre os três termos iniciais \(r_1,r_2,r_3\), dada por Jacobi. Ela poderia, em princípio, produzir uma relação nova de peso quatro ao combinar os relatores exatos.

Calculamos a expansão de Magnus do produto \(R_1R_2R_3\). A parte de grau três se cancela. A parte de grau quatro é:
\[
-[X_1,r_2]+[X_2,r_1]+[X_2,r_2]-[X_3,r_1].
\]
Logo, a elevação da única dependência de grau três já pertence ao submódulo gerado pelos seis colchetes listados na seção anterior; ela não acrescenta uma sétima relação independente.

Além disso, conjugação de um relator por um meridiano acrescenta precisamente um colchete \([X_j,r_i]\) no grau quatro. Produtos, inversos e conjugados dos três relatores não produzem outra direção de grau quatro: qualquer cancelamento dos termos líderes de grau três é múltiplo da única relação de Jacobi, cuja elevação acabamos de calcular.

Assim, sob a apresentação de Milnor e o sistema periférico fixado, as relações de grau quatro têm posto exatamente seis.

Concluímos:
\[
\boxed{G_4/G_5\cong\mathbb Z^{12}.}
\]

## 5. Ação dos meridianos sobre a camada de grau três

O colchete graduado induz:
\[
(G/G_2)\otimes(G_3/G_4)\longrightarrow G_4/G_5.
\]
Na base sobrevivente de grau três da Etapa 191, a ação é:
\[
\begin{array}{c|ccc}
b & [X_1,b]&[X_2,b]&[X_3,b]\\ \hline
b_{112}&b_{1112}&-b_{1122}&b_{1213}\\
b_{113}&b_{1113}&-b_{1213}&-b_{1133}\\
b_{122}&b_{1122}&-b_{1222}&-b_{1223}\\
b_{133}&b_{1133}&-b_{1233}&-b_{1333}\\
b_{223}&b_{1223}&b_{2223}&-b_{2233}\\
b_{233}&b_{1233}&b_{2233}&-b_{2333}
\end{array}
\]
As 18 imagens geram todas as 12 classes da base de \(G_4/G_5\). Portanto, a aplicação de ação é sobrejetiva. Ela não é injetiva: seu domínio tem posto 18 e seu contradomínio posto 12.

Esta é a interpretação estrutural do resultado: toda a camada de peso quatro é gerada pela ação dos meridianos sobre a camada de peso três, embora existam seis dependências integrais entre as 18 imagens.

## 6. Verificação computacional reproduzível

O script scripts/borromean_g4_g5_audit.py:
1. constrói os relatores exatos da Etapa 186;
2. calcula suas expansões de Magnus até grau quatro;
3. constrói a base de Lyndon de comprimento quatro;
4. calcula a matriz das seis relações de grau quatro;
5. verifica posto seis e um menor unimodular;
6. verifica que a elevação da relação de Jacobi está no submódulo das seis relações;
7. reduz corretamente os 18 colchetes de ação e verifica posto 12.

A aritmética é inteira/racional exata. O script não substitui a justificativa topológica da apresentação nem a análise da normal closure; ele torna reproduzíveis as contas algébricas.

## 7. Errata técnica de script anterior

Ao preparar esta etapa, a auditoria dos códigos identificou um erro de representação na rotina de bracketing de Lyndon do script scripts/borromean_g3_g4_audit.py, da Etapa 190: o caso de uma letra devolvia uma tupla aninhada. A linha foi corrigida para devolver a palavra de uma letra no formato usado pela álgebra associativa. A derivação matemática da Etapa 190 não muda; a correção faz o script corresponder às convenções e aos testes descritos no diário.

## 8. Limites e próxima etapa

O resultado descreve somente a camada \(G_4/G_5\) e a ação graduada correspondente. Não classifica o grupo completo nem o enlace por isotopia ambiente.

Etapa 193 — estudar as relações de peso cinco, a dimensão livre \(L_5(3)\), as consequências das relações periféricas e as possíveis novas dependências levantadas pela syzygy de Jacobi e por seus colchetes.
