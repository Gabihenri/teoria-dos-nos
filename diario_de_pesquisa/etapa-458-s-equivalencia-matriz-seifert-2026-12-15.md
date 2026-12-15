# Etapa 458 — S-equivalência e independência da matriz de Seifert — 15/12/2026

## 1. Questão e resultado

A matriz de Seifert depende da superfície e da base escolhidas. A questão é provar que
\[
\det(V-tV^T)
\]
não depende dessas escolhas, salvo multiplicação por uma unidade de Laurent \(\pm t^k\).

A resposta clássica é a S-equivalência: matrizes de Seifert de superfícies orientadas com a mesma fronteira são ligadas por congruências unimodulares e ampliações/reduções elementares. Esta etapa audita e explicita a parte algébrica dessa afirmação. A parte geométrica será citada como teorema, não simulada como prova.

## 2. Mudança de base

Se \(P\in GL_n(\mathbb Z)\) é a matriz de mudança de base, então \(\det P=\pm1\) e a matriz de Seifert transforma-se por congruência:
\[
V'=P^TVP.
\]
Logo
\[
V'-t(V')^T
=P^T(V-tV^T)P.
\]
Tomando determinantes:
\[
\det(V'-t(V')^T)
=(\det P)^2\det(V-tV^T)
=\det(V-tV^T).
\]
Portanto, uma mudança integral de base não altera sequer o representante escolhido do determinante.

## 3. Estabilização e ampliações elementares

Uma cirurgia de superfície ao longo de um arco (equivalente, na descrição por bandas, a acrescentar uma alça/tubo apropriado) acrescenta dois geradores à primeira homologia. Com bases compatíveis, a nova matriz tem uma das formas elementares:
\[
B_1=
\begin{pmatrix}
A&0&0\\
\eta^T&0&0\\
0&1&0
\end{pmatrix},
\qquad
B_2=
\begin{pmatrix}
A&\xi&0\\
0&0&1\\
0&0&0
\end{pmatrix},
\]
em que \(\eta,\xi\) são vetores inteiros.

Para ambas as formas, uma expansão do determinante pela última linha/coluna dá
\[
\boxed{\det(B_i-tB_i^T)=t\det(A-tA^T),\quad i=1,2.}
\]
A redução é a operação inversa e divide o determinante por \(t\). Como \(t\) é unidade no anel de Laurent \(\mathbb Z[t^{\pm1}]\), a classe do determinante até \(\pm t^k\) permanece inalterada.

### Cálculo explícito

Para a primeira forma,
\[
B_1-tB_1^T=
\begin{pmatrix}
A-tA^T&-t\eta&0\\
\eta^T&0&-t\\
0&1&0
\end{pmatrix}.
\]
Expandindo pela última linha, o menor restante tem bloco diagonal \(A-tA^T\) e entrada \(-t\); os sinais dos cofatores se compensam, resultando em \(t\det(A-tA^T)\).

Para a segunda forma, a expansão análoga pela última linha resulta no mesmo fator \(t\). O verificador simbólico testa ambas as identidades com \(A\) genérica de ordem dois e vetores arbitrários.

## 4. Teorema geométrico de S-equivalência

O argumento geométrico tem duas partes:

1. Duas superfícies de Seifert orientadas com a mesma fronteira podem ser conectadas por uma sequência finita de isotopias e cirurgias ao longo de arcos (ou operações inversas).
2. Isotopias preservam os números de enlace que compõem a matriz; cada cirurgia altera a matriz por uma ampliação elementar, depois de escolher bases compatíveis.

Consequentemente, quaisquer duas matrizes de Seifert do mesmo enlace orientado são S-equivalentes. A definição de S-equivalência inclui ampliações, reduções e congruências unimodulares.

**Escopo bibliográfico:** Fushida-Hardy, notas de Knot Theory de Stanford, Teorema 6.1.1 e Definição/Teorema 6.1.2–6.1.3; Livingston, *Knot Theory* (MAA, 1993), seção sobre matrizes de Seifert e polinômio de Alexander. As notas de Stanford explicitam o mecanismo geométrico e as duas formas de ampliação. Livingston registra a consequência determinantal: congruência não altera o determinante e estabilização o multiplica por \(t\).

## 5. Conclusão: independência da superfície

Combinando o teorema geométrico com os cálculos algébricos:
\[
V\sim_S V'
\quad\Longrightarrow\quad
\det(V-tV^T)\doteq\det(V'-t(V')^T).
\]
Assim, para um nó orientado, o polinômio de Alexander definido por uma matriz de Seifert é independente da superfície e da base, até a unidade \(\pm t^k\).

Esta é uma prova clássica, não uma alegação de resultado novo. A demonstração geométrica do teorema de conexão de superfícies é citada; o verificador não pretende substituí-la.

## 6. Testes computacionais exatos

O script verifica seis identidades:
- as duas ampliações elementares multiplicam o determinante por \(t\);
- congruência por cisalhamento unimodular preserva o determinante;
- permuta de base preserva o determinante;
- reprodução do polinômio do trevo da Etapa 457;
- estabilização do trevo altera o representante apenas pelo fator unitário \(t\).

A identidade para qualquer \(P\in GL_n(\mathbb Z)\) é provada diretamente pela multiplicatividade do determinante; os testes de cisalhamento e permuta são verificações representativas, não substitutos dessa prova.

## 7. Limites e distinções

- S-equivalência é um invariante algébrico derivado da classe do nó; não é uma classificação completa de nós.
- A igualdade do polinômio de Alexander não implica equivalência de nós.
- O argumento cobre nós e enlaces orientados conforme o teorema citado; convenções de normalização para enlaces com várias componentes podem introduzir potências fracionárias de \(t\) e sinais. O foco computacional desta etapa é a matriz quadrada e a unidade \(t\).
- Não foi feita alegação de originalidade ou prioridade.

## 8. Próxima etapa

Etapa 459 — iniciar o polinômio de Jones pelo colchete de Kauffman: definição local, normalização pelo writhe, invariância por Reidemeister I/II/III e cálculo do trevo. A auditoria vai separar a prova combinatória da implementação computacional.

## Arquivos

- Verificador: \`scripts/borromean_stage458_seifert_s_equivalence.py\`
- Certificado: \`certificados/borromean_stage458_seifert_s_equivalence.json\`
- Workflow: \`.github/workflows/borromean-stage458.yml\`

**Status:** aguardando CI.
