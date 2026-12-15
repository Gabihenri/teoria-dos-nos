# Etapa 540 — restrição da cohomologia aos subgrupos cônicos — 15/12/2026

## Objetivo

Calcular explicitamente a aplicação de restrição
\[
H^2(\Gamma;\mathbb Z)\longrightarrow
H^2(C_2;\mathbb Z)\oplus H^2(C_3;\mathbb Z)\oplus
H^2(C_\Delta;\mathbb Z),
\]
para
\[
\Gamma=\langle x,y,z\mid x^2=y^3=z^\Delta=xyz=1\rangle,
\qquad \Delta\ge7.
\]

## Apresentação de extensões centrais

Para um núcleo infinito cíclico \(\langle h\rangle\cong\mathbb Z\), uma extensão central é descrita por levantamentos \(X,Y,Z\) dos geradores do quociente e por inteiros \(d,a,b,c\):
\[
X^2=h^a,\qquad Y^3=h^b,\qquad
Z^\Delta=h^c,\qquad XYZ=h^d.
\]
A escolha de outros levantamentos
\[
X'=h^uX,\quad Y'=h^vY,\quad Z'=h^wZ
\]
altera o vetor \((d,a,b,c)\) por
\[
(d,a,b,c)\mapsto(d+u+v+w,\ a+2u,\ b+3v,\ c+\Delta w).
\]
Assim, a classificação por extensões centrais com identificações fixadas do núcleo e do quociente é o cokernel da matriz
\[
A_\Delta=
\begin{pmatrix}
1&1&1\\
2&0&0\\
0&3&0\\
0&0&\Delta
\end{pmatrix}.
\]
Essa é a apresentação explícita da fórmula de \(H^2\) de grupos Fuchsianos com assinatura fechada, equivalente à apresentação por geradores e relações de Patterson (1975, Proposition 1).

Os máximos divisores comuns dos menores de ordem 3 de \(A_\Delta\) são
\[
6,\quad 2\Delta,\quad 3\Delta,\quad 6\Delta.
\]
Portanto, o subgrupo de torção do cokernel tem ordem
\[
\gcd(6,2\Delta,3\Delta,6\Delta)=\gcd(6,\Delta),
\]
e o posto livre é 1. Recuperamos
\[
H^2(\Gamma;\mathbb Z)\cong
\mathbb Z\oplus\mathbb Z_{\gcd(6,\Delta)},
\]
em concordância com Hughes (2023, Theorems 1.2(a) e 1.4(a)).

## Aplicação de restrição

Como
\[
H^2(C_m;\mathbb Z)\cong\mathbb Z/m\mathbb Z,
\]
a restrição aos três estabilizadores cônicos é
\[
\operatorname{res}:
H^2(\Gamma;\mathbb Z)\longrightarrow
\mathbb Z/2\oplus\mathbb Z/3\oplus\mathbb Z/\Delta,
\]
\[
[(d,a,b,c)]\longmapsto
(a\bmod2,\ b\bmod3,\ c\bmod\Delta).
\]
A fórmula é bem definida porque as mudanças de levantamento alteram \(a,b,c\) por múltiplos de \(2,3,\Delta\), respectivamente. Ela é sobrejetiva: qualquer tripla de resíduos pode ser representada escolhendo \(a,b,c\) arbitrariamente.

Seu núcleo é infinito cíclico. De fato, se \(a=2u\), \(b=3v\), \(c=\Delta w\), subtrair a combinação correspondente das três colunas de \(A_\Delta\) deixa o representante \((d-u-v-w,0,0,0)\). Nenhuma combinação não nula das colunas tem as três últimas coordenadas nulas. Logo
\[
\ker(\operatorname{res})\cong\mathbb Z.
\]
Temos a sequência exata
\[
0\longrightarrow\mathbb Z
\longrightarrow H^2(\Gamma;\mathbb Z)
\xrightarrow{\operatorname{res}}
\mathbb Z/2\oplus\mathbb Z/3\oplus\mathbb Z/\Delta
\longrightarrow0.
\]
Isso esclarece a diferença entre o grupo global \(H^2\) e suas três restrições locais: a aplicação conjunta registra os três resíduos e deixa um núcleo livre de posto um.

## Classe da extensão de cirurgia

A apresentação integral registrada na etapa 530 é
\[
X^2=h,\qquad Y^3=h^{-1},\qquad
Z^\Delta=h^{sq},\qquad XYZ=1,
\]
com \(s=\operatorname{sgn}(p-6q)\) e \(\Delta=|p-6q|\).

Portanto, na convenção acima, a classe é representada por
\[
(d,a,b,c)=(0,1,-1,sq).
\]
Sua restrição conjunta é
\[
\boxed{\operatorname{res}([e_{p/q}])=
(1\bmod2,\ -1\bmod3,\ sq\bmod\Delta).}
\]
Em particular, a restrição ao subgrupo cônico de ordem \(\Delta\) é precisamente o resíduo local estudado na etapa 535. As duas outras coordenadas são fixas na convenção da apresentação de cirurgia.

Para o exemplo \(\Delta=9\), \((p,q)=(3,-1)\) e \((3,2)\), as restrições são
\[
(1,2,8)\quad\text{e}\quad(1,2,7)
\]
em \(\mathbb Z/2\oplus\mathbb Z/3\oplus\mathbb Z/9\). Logo as classes são distintas quando as identificações dos geradores cônicos e do núcleo são mantidas.

## Limite de classificação

A distinção das classes em \(H^2(\Gamma;\mathbb Z)\) com identificações fixadas não é, sozinha, um teorema de não-isomorfismo dos grupos totais. Um isomorfismo abstrato pode:
1. inverter o gerador central \(h\);
2. induzir um automorfismo do quociente;
3. transportar simultaneamente as classes de restrição.

As etapas 536–538 restringem a ação no gerador de ordem \(\Delta\) a inversão para a família hiperbólica, mas ainda é necessário acompanhar a ação completa nas três coordenadas e demonstrar que o isomorfismo do grupo total preserva o núcleo central característico com a identificação adequada. Portanto, o exemplo de \(\Delta=9\) permanece uma distinção de classes sob as identificações fixadas, não é promovido aqui a não-isomorfismo abstrato.

## Verificação computacional

O script:
- calcula os menores de ordem 3 da matriz \(A_\Delta\);
- verifica o fator de torção \(\gcd(6,\Delta)\);
- verifica a sobrejetividade da fórmula de restrição em representantes;
- verifica a forma da classe de cirurgia \((1,-1,sq)\);
- testa o exemplo de \(\Delta=9\).

A verificação finita não substitui a demonstração algébrica da sequência exata nem prova a classificação abstrata dos grupos totais.

## Referências

- Hughes, S. “Cohomology of Fuchsian groups and non-Euclidean crystallographic groups.” *manuscripta mathematica* 170 (2023), 659–676. DOI: 10.1007/s00229-022-01369-z.
- Patterson, S. J. “On the Cohomology of Fuchsian Groups.” *Glasgow Mathematical Journal* 17 (1976), 123–132. DOI: 10.1017/S0017089500002615.

## Conclusão

A restrição conjunta às três classes cônicas é sobrejetiva e tem núcleo infinito cíclico. A classe da extensão de cirurgia tem vetor local
\[
(1,-1,sq)\in
\mathbb Z/2\oplus\mathbb Z/3\oplus\mathbb Z/\Delta.
\]
Isso fornece a ligação explícita entre a apresentação de cirurgia e as classes de cohomologia local. A classificação por isomorfismo abstrato dos grupos totais permanece aberta até controlar a ação combinada na classe global.

## Próxima etapa

Determinar a ação dos automorfismos do grupo triangular e da inversão da fibra no cokernel de \(A_\Delta\), não apenas na terceira coordenada. Formular o critério de equivalência das classes de extensão e testá-lo no exemplo \(\Delta=9\).

## Homologação

CI aprovada nas execuções `49616007215` e `49615997322`; job `verify` concluído com `success` em ambas.
