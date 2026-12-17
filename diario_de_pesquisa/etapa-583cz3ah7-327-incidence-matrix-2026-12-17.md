# Etapa 583-CZ.3-AH.7.327 — matriz de incidência dos elementos residuais

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** testemunha exata AH.7.322 e lemas de transição/ciclo AH.7.325–326.

## 1. Matriz exata

Ordenando as coberturas essenciais como
\[
(4,132,260,388,516,772)
\]
e os elementos residuais como ((8,9,10)), a matriz de incidência é
\[
M=
\begin{pmatrix}
1&1&1\\
1&0&0\\
1&0&1\\
1&0&0\\
0&1&1\\
0&0&1
\end{pmatrix}.
\]
As linhas são os rótulos ({8,9,10},{8},{8,10},{8},{9,10},{10}). Há cinco linhas distintas e três colunas distintas.

## 2. Fórmula pelos geradores bloqueadores

Para cada (x\in B_i), defina o conjunto de índices bloqueadores
\[
D_x=\{j\in I\setminus\{i\}:x\in B_j\},
\]
onde (I) é o conjunto de índices internos. A fatia externa (J) da testemunha não cobre nenhum dos elementos (8,9,10). Portanto, para uma cobertura essencial (K),
\[
x\in R(K)\quad\Longleftrightarrow\quad K\cap D_x=\varnothing.
\]
Assim, cada coluna de (M) é o vetor de incidência das coberturas essenciais que evitam todos os geradores de (D_x).

O verificador calcula (D_x) diretamente dos geradores, reconstrói cada coluna pela fórmula e compara com os rótulos exatos importados do certificado AH.7.322.

## 3. Interpretação

A matriz tem posto real 3. Isso apenas confirma que as três colunas são linearmente independentes; não implica que todas as matrizes binárias de seis linhas e três colunas sejam realizáveis.

O aspecto estrutural mais útil é a representação de cada coluna como um padrão de evitação de um conjunto de geradores. Uma realização com seis ou sete rótulos deve produzir simultaneamente colunas desse tipo, usando os mesmos vértices/coberturas e respeitando as fibras e a fatia externa única.

## 4. Limite lógico e próximo alvo

A matriz é uma descrição exata da testemunha de cinco rótulos, não uma classificação de todas as matrizes possíveis. Não se conclui impossibilidade de seis ou sete rótulos e o limite permanece
\[
5\leq\max|\mathcal M(C)|\leq7.
\]

Próximo alvo: classificar os vetores de evitação (v(D)=({\bf1}_{K\cap D=\varnothing})_{K\in\mathcal E}) sobre o conjunto de coberturas essenciais (mathcal E), e determinar quais famílias de três vetores podem produzir seis ou sete linhas distintas sob as restrições de fibra.

## 5. Verificação

O script `scripts/verify_stage583cz3ah7_327_incidence_matrix.py` reconstrói a matriz, calcula os conjuntos bloqueadores, verifica cada coluna, conta padrões distintos e preserva o certificado base. Três testes cobrem a matriz exata, os padrões e a não incidência da fatia externa sobre (B_i).

**Estado:** matriz exata demonstrada para a testemunha; representação por conjuntos bloqueadores verificada; classificação geral em aberto.

## 6. CI e homologação

A execução GitHub Actions [50034403495](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50034403495) concluiu com sucesso. O verificador exato e os três testes automatizados passaram. A homologação cobre a matriz e a reconstrução por conjuntos bloqueadores da testemunha AH.7.322; não constitui classificação geral de todas as matrizes realizáveis.

**AH.7.327 homologada pela CI.**
