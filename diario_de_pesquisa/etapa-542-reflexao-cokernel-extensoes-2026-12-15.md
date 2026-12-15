# Etapa 542 — matriz integral da reflexão no cokernel — 15/12/2026

## Objetivo

Escrever explicitamente o automorfismo de reflexão do grupo triangular
\[
\Gamma=\langle x,y,z\mid x^2=y^3=z^\Delta=xyz=1\rangle
\]
e calcular sua ação no grupo de classes de extensões centrais
\[
H^2(\Gamma;\mathbb Z)\cong\operatorname{coker}(A_\Delta).
\]

A etapa corrige e completa a análise preliminar da etapa 541: agora a ação é calculada diretamente nos quatro parâmetros de levantamento, não inferida apenas das restrições locais.

## 1. Automorfismo de reflexão

Defina
\[
\alpha(x)=x,\qquad
\alpha(y)=xy^{-1}x^{-1},\qquad
\alpha(z)=xy.
\]
Então:
- \(\alpha(x)^2=1\);
- \(\alpha(y)^3=xy^{-3}x^{-1}=1\);
- \(\alpha(z)^\Delta=(xy)^\Delta=z^{-\Delta}=1\), pois \(xy=z^{-1}\);
- \(\alpha(x)\alpha(y)\alpha(z)=x(xy^{-1}x^{-1})(xy)=1\).

Logo \(\alpha\) é um endomorfismo de \(\Gamma\). Aplicando-o duas vezes, obtém-se a identidade nos geradores; portanto é um automorfismo involutivo. É a realização algébrica da reflexão que fixa o cone de ordem 2 e inverte os outros dois geradores periféricos, com conjugação necessária para preservar a relação ordenada \(xyz=1\).

## 2. Levantamento a uma extensão central

Considere uma extensão central com lifts \(X,Y,Z\) e núcleo \(\langle h\rangle\cong\mathbb Z\):
\[
X^2=h^a,\quad Y^3=h^b,\quad Z^\Delta=h^c,\quad XYZ=h^d.
\]
Escolha lifts para as imagens por \(\alpha\):
\[
X'=X,\qquad Y'=XY^{-1}X^{-1},\qquad Z'=XY.
\]
Então:
\[
(X')^2=h^a,\qquad (Y')^3=h^{-b}.
\]
Da relação \(XYZ=h^d\), temos \(XY=h^dZ^{-1}\), e assim
\[
(Z')^\Delta=(XY)^\Delta=h^{d\Delta}Z^{-\Delta}
=h^{d\Delta-c}.
\]
Finalmente,
\[
X'Y'Z'=X(XY^{-1}X^{-1})(XY)=X^2=h^a.
\]
Portanto a ação nos parâmetros é a transformação integral
\[
\boxed{T_\Delta(d,a,b,c)=(a,a,-b,\Delta d-c).}
\]

## 3. Compatibilidade com mudanças de levantamentos

A mudança \(X\mapsto h^uX\), \(Y\mapsto h^vY\), \(Z\mapsto h^wZ\) altera o vetor por uma coluna da matriz
\[
A_\Delta=
\begin{pmatrix}
1&1&1\\
2&0&0\\
0&3&0\\
0&0&\Delta
\end{pmatrix}.
\]
Denotando suas colunas por \(r_1,r_2,r_3\), cálculo direto dá:
\[
T_\Delta(r_1)=r_1+r_3,\qquad
T_\Delta(r_2)=-r_2+r_3,\qquad
T_\Delta(r_3)=0.
\]
Logo \(T_\Delta\) preserva a rede de mudanças de levantamento e induz um endomorfismo do cokernel.

Mais fortemente, para todo \(v=(d,a,b,c)\in\mathbb Z^4\),
\[
T_\Delta(v)+v
=(a+d,2a,0,\Delta d)
=a\,r_1+d\,r_3.
\]
Assim, no cokernel:
\[
\boxed{[T_\Delta(v)]=-[v].}
\]
Em particular, a reflexão age como menos a identidade em todo \(H^2(\Gamma;\mathbb Z)\), incluindo o fator livre e o torsional. Como \(-1\) é invertível e \(T_\Delta^2\) difere da identidade por uma coluna de \(A_\Delta\), a ação induzida é uma involução.

## 4. Classe da cirurgia

Para a classe da etapa 540,
\[
e_c=[(0,1,-1,c)],\qquad c=sq,
\]
a transformação fornece
\[
T_\Delta(0,1,-1,c)=(1,1,1,-c).
\]
A diferença entre esse vetor e o representante de \(-e_c\), que é \((0,-1,1,-c)\), é
\[
(1,2,0,0)=r_1.
\]
Portanto:
\[
[T_\Delta(e_c)]=-e_c.
\]

A reflexão não introduz uma transformação independente e arbitrária da coordenada livre: sua ação no cokernel inteiro é exatamente o sinal global.

## 5. Consequências e limites

Para extensões com as identificações de base e fibra fixadas, a classe vive no cokernel integral. Sob a reflexão da base, ela muda de sinal. Sob a inversão independente do gerador central \(h\mapsto h^{-1}\), também muda de sinal. A composição das duas ações fixa a classe.

Isso fecha a lacuna algébrica da etapa 541 sobre a ação integral da reflexão. Não fecha, por si só, a classificação de isomorfismos abstratos entre todos os grupos totais: ainda é necessário demonstrar, para a família precisa em estudo, que o centro infinito é característico e que todo isomorfismo induz no quociente um dos automorfismos já controlados. A etapa também não afirma que toda classe de extensão considerada é realizada por uma cirurgia.

## 6. Verificação computacional

O script verifica:
- as imagens das três colunas da rede de mudanças de levantamentos;
- a identidade integral \(T_\Delta(v)+v=a r_1+d r_3\);
- a involutividade no cokernel;
- a ação sobre os representantes de cirurgia;
- uma grade finita de vetores e \(\Delta=7,\ldots,150\).

A prova geral é a identidade algébrica da seção 3; os testes computacionais são redundantes e servem como controle de implementação, não como substituto da prova.

## Conclusão

A ação da reflexão no grupo global de extensões centrais é exatamente
\[
[T_\Delta]=-\operatorname{id}_{H^2(\Gamma;\mathbb Z)}.
\]
A coordenada livre não produz uma obstrução adicional: ela também troca de sinal. A próxima tarefa é tratar a caracteristicidade do centro e a indução de isomorfismos totais, para então transformar o critério cohomológico em um critério de classificação de grupos.

## Próxima etapa

Investigar a caracteristicidade do centro infinito nos grupos totais da família Seifert e provar que todo isomorfismo entre eles induz um isomorfismo dos quocientes triangulares, incluindo os casos-limite \(\Delta=6\) e as restrições necessárias nos parâmetros de cirurgia.

## Referências

- Hughes, S. “Cohomology of Fuchsian groups and non-Euclidean crystallographic groups.” *manuscripta mathematica* 170 (2023), 659–676.
- Zieschang, H. “On the Homeotopy Groups of Surfaces.” *Mathematische Annalen* 206 (1973), 1–21.

## Homologação

CI aprovada nas execuções `49616741634` e `49616732221`; job `verify` concluído com `success` em ambas.
