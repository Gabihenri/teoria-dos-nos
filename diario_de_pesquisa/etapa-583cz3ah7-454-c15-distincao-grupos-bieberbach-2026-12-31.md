# Etapa 583-CZ.3-AH.7.454-C15 — distinção integral dos três grupos de Bieberbach

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7454_c15_bieberbach_distinction.py\`

## 1. Questão

A AH.7.453-C15 identificou três classes sem torção em \(H^2(G,L)\). Classes distintas de cohomologia não são automaticamente grupos não isomorfos. Nesta etapa, distinguimos os grupos por invariantes integrais da ação de holonomia.

As três classes, nas coordenadas \((m,a_3,a_4,c_3)\), são
\[
(0,0,1,1),\quad(1,1,0,1),\quad(1,1,1,1).
\]
O subgrupo de translações é \(T=\langle L,S\rangle\cong\mathbb Z^4\), e \(E/T\cong C_2\). A conjugação por \(R\) induz uma involução integral \(H\) em \(T\).

## 2. Invariante integral da holonomia

Para uma involução \(H\in GL(T)\), definimos
\[
T^+=\ker(H-I),\qquad T^-=\ker(H+I),
\]
e o índice
\[
d(H)=[T:T^++T^-].
\]
Como \(T^+\) e \(T^-\) são definidos intrinsecamente por \(H\), o índice \(d(H)\) é preservado por conjugação em \(GL(4,\mathbb Z)\).

Nas bases de translações construídas na AH.7.453-C15, as matrizes são:
\[
H_1=\begin{pmatrix}
-1&0&0&0\\0&-1&0&0\\2&0&1&0\\0&6&0&1
\end{pmatrix},\quad
H_2=\begin{pmatrix}
-1&0&0&0\\0&1&0&2\\3&0&1&0\\0&0&0&-1
\end{pmatrix},
\]
\[
H_3=\begin{pmatrix}
-1&0&0&0\\0&1&0&2\\3&0&1&1\\0&0&0&-1
\end{pmatrix}.
\]
Todas satisfazem \(H_i^2=I\). Bases integrais explícitas para os reticulados fixo e anti-fixo são:

| Classe | Base de \(T^+\) | Base de \(T^-\) | \(d(H)\) |
|---|---|---|---:|
| \(0011\) | \(e_3,e_4\) | \((-1,0,1,0),(0,-1,0,3)\) | 1 |
| \(1101\) | \(e_2,e_3\) | \((-2,0,3,0),(0,-1,0,1)\) | 2 |
| \(1111\) | \(e_2,e_3\) | \((-2,0,3,0),(-1,-3,0,3)\) | 6 |

Os determinantes das matrizes formadas concatenando as bases fixas e anti-fixas têm valores absolutos \(1,2,6\). Portanto,
\[
d(H_1)=1,\qquad d(H_2)=2,\qquad d(H_3)=6.
\]
Como esses índices são diferentes, as três representações de holonomia não são conjugadas por matrizes de \(GL(4,\mathbb Z)\).

## 3. Por que isso distingue os grupos

Em cada grupo \(E_i\), \(T_i\) é o único subgrupo abeliano normal maximal. Para justificar a característica, suponha que um subgrupo normal abeliano \(A\) contenha \(g\notin T_i\). A conjugação por \(g\) induz \(H_i\ne I\) em \(T_i\). Para todo \(t\in T_i\), o comutador \([g,t]\) pertence a \(A\cap T_i\) por normalidade. Como \(A\) é abeliano, esse comutador deve ser fixado por \(H_i\); mas \([g,t]\) pertence à imagem de \(H_i-I\), na qual \(H_i\) age como \(-I\). Como \(T_i\) não tem torção, segue que \((H_i-I)t=0\) para todo \(t\), contradizendo \(H_i\ne I\). Logo todo subgrupo abeliano normal está contido em \(T_i\), que é característico.

Qualquer isomorfismo abstrato \(E_i\to E_j\) teria de preservar esses subgrupos característicos e induzir uma equivalência integral entre as ações de holonomia. Como os índices \(1,2,6\) são distintos, isso é impossível.

Concluímos:
\[
\boxed{E_1,\ E_2,\ E_3\text{ são dois a dois não isomorfos}.}
\]
Portanto, as três classes sem torção dão três grupos de Bieberbach abstratamente distintos.

## 4. Centro, subgrupo comutador e abelianização

Defina
\[
p=(1,0,-1,0),\qquad q=(0,2,0,-3).
\]
A imagem \((M-I)L\) é \(\langle2p,q\rangle\), e o comutador adicional \([R,S]\) é representado por \(B\).

| Classe | Centro \(Z(E)\) | Comutador \(E'\) | Abelianização |
|---|---|---|---|
| \(0011\) | \(\langle e_3,S\rangle\cong\mathbb Z^2\), com \(2S=e_4\) | \(\langle2p,q\rangle\cong\mathbb Z^2\) | \(\mathbb Z^2\oplus(\mathbb Z/2)^2\) |
| \(1101\) | \(\langle e_3,e_4\rangle\cong\mathbb Z^2\) | \(\langle p,q\rangle\cong\mathbb Z^2\) | \(\mathbb Z^2\oplus\mathbb Z/2\) |
| \(1111\) | \(\langle e_3,e_4\rangle\cong\mathbb Z^2\) | \(\langle p,q\rangle\cong\mathbb Z^2\) | \(\mathbb Z^2\oplus\mathbb Z/2\) |

O centro e a abelianização já separam a primeira extensão das outras duas, mas não distinguem \(E_2\) de \(E_3\). O índice integral \(d(H)\) separa também esse par.

## 5. Conclusão e limites

**Demonstrado:** os três grupos de Bieberbach de dimensão quatro construídos na AH.7.453-C15 são dois a dois não isomorfos como grupos abstratos. A prova usa um invariante integral da representação de holonomia, além dos cálculos de centro, comutador e abelianização.

**Ainda não demonstrado:** classificação das variedades compactas planas até difeomorfismo ou equivalência afim, cálculo de seus invariantes geométricos mais finos, ou qualquer identificação com \(L(15,1)\). A não isomorfia dos grupos fundamentais implica que as variedades correspondentes não são difeomorfas, mas não determina uma classificação completa de suas estruturas afins.

Não se faz alegação de originalidade ou prioridade.
