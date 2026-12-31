# Cálculo independente do polinômio de Alexander do trevo por cálculo de Fox

## 1. Motivação

O capítulo 13 obteve \(\Delta_{3_1}(t)\doteq t-1+t^{-1}\) a partir de uma matriz de Seifert. Aqui fazemos uma auditoria independente usando uma apresentação do grupo do nó e derivadas de Fox.

## 2. Apresentação do grupo

Uma apresentação Wirtinger padrão do grupo do trevo é
\[
G(3_1)=\langle x,y\mid xyx=yxy\rangle.
\]
Escolhemos o relator
\[
r=xyx(yxy)^{-1}=xyxy^{-1}x^{-1}y^{-1}.
\]
A abelianização envia os dois geradores meridianos para \(t\):
\[
\phi(x)=\phi(y)=t.
\]

## 3. Derivadas de Fox

As derivadas formais satisfazem
\[
\frac{\partial(uv)}{\partial x}
=\frac{\partial u}{\partial x}
+u\frac{\partial v}{\partial x},\quad
\frac{\partial x}{\partial x}=1,\quad
\frac{\partial x^{-1}}{\partial x}=-x^{-1}.
\]
Aplicando a regra de produto:
\[
\frac{\partial r}{\partial x}
=1+xy-xyxy^{-1}x^{-1},
\]
\[
\frac{\partial r}{\partial y}
=x-xyxy^{-1}-r.
\]
Após a abelianização, \(\phi(r)=1\), e
\[
\phi\left(\frac{\partial r}{\partial x}\right)=1+t^2-t=t^2-t+1,
\]
\[
\phi\left(\frac{\partial r}{\partial y}\right)=t-t^2-1=-(t^2-t+1).
\]

## 4. Ideal de Alexander

A matriz de Alexander tem uma linha:
\[
A(t)=\begin{pmatrix}t^2-t+1&-(t^2-t+1)\end{pmatrix}.
\]
O primeiro ideal de Alexander é gerado pelos menores de ordem um. Seu máximo divisor comum é
\[
\Delta_{3_1}(t)\doteq t^2-t+1.
\]
Multiplicando por \(t^{-1}\), obtemos
\[
\boxed{\Delta_{3_1}(t)\doteq t-1+t^{-1}.}
\]
Isso coincide com o cálculo por matriz de Seifert do capítulo 13.

## 5. Consequência para o gênero

O span do polinômio é dois. Pela desigualdade clássica
\[
\operatorname{span}\Delta_K(t)\leq2g_3(K),
\]
segue \(g_3(3_1)\geq1\). Com a superfície de Seifert de gênero um construída no capítulo 12, recuperamos \(g_3(3_1)=1\).

Este capítulo não prova novamente a desigualdade geral de Alexander; usa-a como teorema clássico. O ganho é um segundo cálculo do polinômio a partir do grupo.

## 6. Verificador exato

O programa simulacoes/certificado_fox_trevo.py implementa a regra de Fox sobre a palavra livre reduzida do relator. Em seguida aplica a abelianização \(x,y\mapsto t\), usando dicionários de coeficientes inteiros para polinômios de Laurent. O teste compara os resultados com \(t^2-t+1\) e verifica que as duas colunas são opostas.

O código certifica a derivação algébrica para a apresentação declarada. Não prova que a apresentação é a do grupo do trevo: essa identificação vem do diagrama Wirtinger clássico.

## 7. Comparação dos métodos

| Método | Entrada | Resultado | Dependência |
|---|---|---|---|
| Matriz de Seifert (cap. 13) | Superfície e matriz \(V\) | \(\det(V-tV^T)\) | Base e convenção de deslocamento |
| Fox (este capítulo) | Apresentação de grupo e relator | MCD dos menores de Alexander | Apresentação Wirtinger e abelianização |
| Concordância | Duas construções distintas | Mesmo polinômio até unidade | Auditoria cruzada, não prova de invariância geral |

## 8. Estado epistemológico

- **Cálculo algébrico demonstrado:** derivadas de Fox do relator declarado e sua abelianização.
- **Resultado clássico aplicado:** apresentação Wirtinger do grupo do trevo e interpretação do ideal de Alexander.
- **Verificado computacionalmente:** expansão das derivadas e máximo divisor comum dos polinômios de uma variável.
- **Conclusão:** o polinômio tem span dois e fornece a cota inferior \(g_3\geq1\).
- **Limite:** o script não certifica a equivalência topológica entre o diagrama e a apresentação sem o argumento Wirtinger.

## Referências

- R. H. Fox, “Free Differential Calculus. I. Derivation in the Free Group Ring”, *Annals of Mathematics* 57 (1953), 547–560.
- D. Rolfsen, *Knots and Links*, Publish or Perish, 1976.
- W. B. R. Lickorish, *An Introduction to Knot Theory*, Springer, 1997.
