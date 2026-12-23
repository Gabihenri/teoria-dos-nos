# AH.7.723 — transporte linear orientado entre referenciais normais adjacentes

**Data:** 23/12/2026  
**Branch de publicação:** `research/ah-7-723-normal-frame-transitions`

## Objetivo

A AH.7.722 mostrou que a projeção ortogonal entre planos normais adjacentes não é uma identificação orientada válida em toda a fixture: uma transição tem posto 1 e as demais têm determinante negativo. Esta etapa testa uma alternativa algébrica: transportar um referencial completo para o seguinte por uma transformação linear de \(\mathbb Q^3\).

## Dados e convenção

Para cada segmento, usamos as colunas
\[
B_i=[d_i\;n_i\;m_i],\qquad m_i=d_i\times n_i,
\]
com os vetores racionais registrados nas AH.719–AH.720. Definimos
\[
L_{i+1\leftarrow i}=B_{i+1}B_i^{-1}.
\]
Assim, por construção, \(L_{i+1\leftarrow i}d_i=d_{i+1}\), \(L_{i+1\leftarrow i}n_i=n_{i+1}\) e \(L_{i+1\leftarrow i}m_i=m_{i+1}\).

Esta convenção é distinta da mudança de coordenadas \(B_{i+1}^{-1}B_i\) da AH.721: aqui \(L\) é uma transformação linear no espaço ambiente, não uma matriz que apenas converte coordenadas entre bases.

## Matrizes exatas

A partir dos cinco referenciais, obtêm-se:

\[
L_{2\leftarrow1}=\begin{pmatrix}
-4/3&8/3&4/3\\
-8/3&4/3&-4/3\\
-1&-1&1
\end{pmatrix},
\quad
L_{3\leftarrow2}=\begin{pmatrix}
-1/2&1/2&-2/5\\
-1/2&-1/2&0\\
-1/4&1/4&4/5
\end{pmatrix},
\]

\[
L_{4\leftarrow3}=\begin{pmatrix}
-41/45&1&-8/45\\
-41/45&-1&-8/45\\
-2/45&0&49/45
\end{pmatrix},
\]

\[
L_{5\leftarrow4}=\begin{pmatrix}
-259/1476&479/1476&-149/738\\
-809/2952&-71/2952&149/369\\
343/492&343/492&-26/123
\end{pmatrix}.
\]

Os determinantes exatos são
\[
\det L_{2\leftarrow1}=16,\quad
\det L_{3\leftarrow2}=\frac12,\quad
\det L_{4\leftarrow3}=2,\quad
\det L_{5\leftarrow4}=\frac5{32}.
\]
Todos são positivos. Portanto, as quatro transformações são invertíveis e preservam orientação.

## Correção aritmética identificada

A recomputação exata dos vetores explícitos da AH.719 encontrou um erro de quadrado na quinta normal:
\[
n_5=(-6/41,12/41,5/41),\qquad
\|n_5\|^2=\frac{36+144+25}{41^2}=\frac5{41},
\]
e não \(25/41\). Como \(\|d_5\|^2=41/4\), segue
\[
\det B_5=\|d_5\|^2\|n_5\|^2=\frac54,
\]
e não \(25/4\). O determinante final \(5/32\) acima usa o valor recalculado. As matrizes foram obtidas diretamente dos vetores racionais, sem usar o valor incorreto intermediário.

## Interpretação e limites

O resultado estabelece quatro transportes lineares racionais, invertíveis e orientados entre os referenciais da fixture. É uma alternativa algébrica à projeção ortogonal para transportar os três vetores de uma base local.

**Não** se conclui que esses transportes sejam rotações, isometrias ou transformações que fixem a fronteira do patch. Tampouco se construiu uma família contínua com suporte local, uma colagem de discos transversais, um tubo PL embutido ou uma isotopia ambiente relativa à fronteira. A positividade dos determinantes, isoladamente, não resolve nenhuma dessas condições geométricas. A AH.707 permanece reaberta e G2 não está homologada.

## Verificação e status

As matrizes e determinantes foram recalculados nesta etapa com aritmética racional exata. Esta submissão registra a derivação; a homologação depende de verificador independente, testes e CI aprovados no repositório.
