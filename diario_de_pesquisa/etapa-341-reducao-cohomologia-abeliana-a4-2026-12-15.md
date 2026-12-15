# Etapa 341 — Anulação das obstruções abeliana e A4 — 15/12/2026

## Objetivo

Usar a simetria \(C_3\), já bem definida em \(G\) pela Etapa 340, para reduzir a classificação não abeliana
\[
H^1(C_3,G)=\{g\in G:g\sigma(g)\sigma^2(g)=1\}/\sim
\]
a um subgrupo de índice finito.

Não se tenta concluir que o conjunto de cohomologia não abeliana é trivial.

## 1. Cohomologia da abelianização integral

Na base meridiana \(([m_1],[m_2],[m_3])\), a simetria cicla os três vetores. Assim,
\[
P=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix},
\qquad
N=I+P+P^2=
\begin{pmatrix}1&1&1\\1&1&1\\1&1&1\end{pmatrix}.
\]
Logo
\[
\ker N=\{(a,b,c)\in\mathbb Z^3:a+b+c=0\}.
\]
Além disso,
\[
D=I-P=\begin{pmatrix}1&0&-1\\-1&1&0\\0&-1&1\end{pmatrix}.
\]
Temos \(\operatorname{im}D=\ker N\) sobre os inteiros, não apenas sobre \(\mathbb Q\). Um certificado explícito: para \(v=(a,b,c)\), com \(a+b+c=0\), escolha
\[
u=(0,-b,a).
\]
Então \(Du=-v\), e a conjugação torcida correspondente elimina a classe abeliana de \(v\). O menor correspondente tem determinante \(1\), certificando o índice integral.

Portanto
\[
\boxed{H^1(C_3,H_1(G;\mathbb Z))=0.}
\]
Toda classe não abeliana pode ser representada por um cociclo cujo elemento \(g\) pertence a \([G,G]\).

## 2. O quociente equivariante \(A_4\)

A Etapa 337 certifica um epimorfismo equivariante
\[
\Gamma=G\rtimes C_3\longrightarrow A_4=V_4\rtimes C_3,
\]
cuja restrição a \(G\) tem imagem \(V_4=\{1,m_1,m_2,m_3\}\). A ação de \(C_3\) cicla os três elementos não triviais de \(V_4\).

Sobre \(\mathbb F_2\), na base \((m_1,m_2)\), a matriz da ação é
\[
T=\begin{pmatrix}0&1\\1&1\end{pmatrix}.
\]
Como \(I+T+T^2=0\) e \(I-T=I+T\) tem determinante \(1\) em \(\mathbb F_2\), segue que
\[
\boxed{H^1(C_3,V_4)=0.}
\]

## 3. Redução não abeliana efetiva

Primeiro, a obstrução na abelianização pode ser eliminada por conjugação torcida. Depois, a classe da imagem em \(V_4\) também pode ser eliminada, pois \(H^1(C_3,V_4)=0\). Como \(G\to V_4\) é sobrejetivo, o conjugador em \(V_4\) pode ser levantado a \(G\).

Concluímos:
\[
\boxed{\text{Toda classe de }H^1(C_3,G)\text{ possui representante em }K=\ker(G\to V_4).}
\]
O subgrupo \(K\) tem índice quatro e é \(\sigma\)-invariante.

Este é um resultado de redução, não uma classificação completa. Não se conclui que \(H^1(C_3,G)\) seja trivial: ainda é necessário estudar cociclos em \(K\).

## 4. Próxima etapa

Construir uma apresentação explícita de \(K\) pelo método de Reidemeister–Schreier, usando os quatro cosets de \(G/K\cong V_4\). Em seguida, calcular a ação induzida de \(\sigma\) nos geradores de Schreier e estudar a equação de norma nessa apresentação.

## Reprodutibilidade e limites

O verificador \texttt{scripts/borromean_stage341_cohomology_obstruction_reduction.py} confere as matrizes, a fórmula integral de conjugador, a ação em \(V_4\), e a invertibilidade de \(I-T\) sobre \(\mathbb F_2\).

**Conclusão:** as obstruções abeliana e do quociente \(A_4\) desaparecem; a classificação não abeliana permanece aberta. Nenhuma alegação de originalidade ou prioridade é feita.
