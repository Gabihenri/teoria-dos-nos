# Gênero mínimo do trevo: superfície de Seifert e cota de Alexander

## 1. Questão

O capítulo 12 construiu uma superfície de Seifert conexa, orientável, com uma componente de fronteira e gênero um. Isso demonstra \(g_3(3_1)\leq1\). Para provar a igualdade, precisamos de uma cota inferior. Ela vem do teorema clássico
\[
\operatorname{span}\Delta_K(t)\leq2g_3(K).
\]
Para o trevo, o span é dois, logo \(g_3(3_1)\geq1\).

## 2. Matriz de Seifert

Escolha uma base \((a_1,a_2)\) de \(H_1(F;\mathbb Z)\) para a superfície de gênero um. Com a convenção positiva adotada, uma matriz de Seifert é
\[
V=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
\]
Aqui \(V_{ij}=\operatorname{lk}(a_i^+,a_j)\), com \(a_i^+\) deslocado na direção normal positiva.

Na convenção \(\Delta_K(t)\doteq\det(V-tV^T)\), onde \(\doteq\) denota igualdade até unidade \(\pm t^k\), temos
\[
V-tV^T=\begin{pmatrix}1-t&t\\-1&1-t\end{pmatrix}.
\]
Portanto
\[
\det(V-tV^T)=(1-t)^2+t=1-t+t^2.
\]
Na normalização simétrica,
\[
\boxed{\Delta_{3_1}(t)\doteq t-1+t^{-1}.}
\]
Trocas de orientação ou convenção podem substituir \(t\) por \(t^{-1}\), sem alterar o span.

## 3. Cota inferior

Para \(f(t)=\sum_{j=m}^{n}a_jt^j\), com coeficientes extremos não nulos, definimos \(\operatorname{span}f=n-m\). Os expoentes extremos de \(t-1+t^{-1}\) são \(1\) e \(-1\), assim
\[
\operatorname{span}\Delta_{3_1}=2.
\]
Pela desigualdade clássica de Alexander,
\[
2=\operatorname{span}\Delta_{3_1}\leq2g_3(3_1),
\]
e portanto \(g_3(3_1)\geq1\).

## 4. Prova da minimalidade

Do capítulo 12, a construção de Seifert dá \(g_3(3_1)\leq1\). A cota inferior acima dá \(g_3(3_1)\geq1\). Logo
\[
\boxed{g_3(3_1)=1.}
\]
A prova combina uma cota superior geométrica, dada por uma superfície explícita, com uma cota inferior algébrica. A contagem de Euler isolada não provaria minimalidade.

## 5. Certificado computacional

O programa simulacoes/certificado_genero_trevo.py usa aritmética inteira e polinômios esparsos para:
1. calcular \(\det(V-tV^T)=1-t+t^2\);
2. verificar os coeficientes extremos;
3. calcular o span igual a dois;
4. aplicar a cota \(2g\geq\operatorname{span}\Delta\);
5. combinar \(g\geq1\) com a superfície construída de gênero um.

O script verifica a álgebra da matriz e a aritmética das cotas. Não prova o teorema geral sobre o span de Alexander nem substitui a justificação topológica da matriz escolhida.

## 6. Quadro de dependências

| Etapa | Conteúdo | Natureza |
|---|---|---|
| 12 | Fecho de \(\sigma_1^3\) e superfície com \(g=1\) | Construção diagramática |
| 13.2 | Matriz \(V\) e determinante | Cálculo algébrico exato |
| 13.3 | \(\operatorname{span}\Delta_K\leq2g_3(K)\) | Teorema clássico |
| 13.4 | \(g_3(3_1)=1\) | Conclusão pelas duas cotas |

## 7. Estado epistemológico

**Demonstrado neste capítulo, usando o teorema citado:** o gênero mínimo do trevo é um.

**Verificado computacionalmente:** determinante, forma de Laurent, span e aritmética das cotas.

**Resultado clássico utilizado:** a desigualdade entre span de Alexander e duas vezes o gênero de Seifert.

**Não afirmado:** que o script prove o teorema geral ou forneça uma triangulação PL coordenada da superfície em \(\mathbb R^3\).

## Referências

- J. W. Alexander, “Topological Invariants of Knots and Links”, *Transactions of the American Mathematical Society* 30 (1928), 275–306.
- D. Rolfsen, *Knots and Links*, Publish or Perish, 1976.
- C. C. Adams, *The Knot Book*, American Mathematical Society, 2004.
- W. B. R. Lickorish, *An Introduction to Knot Theory*, Springer, 1997.
