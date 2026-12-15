# Etapa 148 — Realização hiperbólica explícita de m004 e limite para localizar o eixo de H — 14/12/2026

## 1. Objetivo

A Etapa 147 concluiu que a identificação individual \(H=h_1\) ou \(H=h_2\) exige uma comparação geométrica orientada. Nesta etapa, procuramos uma realização explícita da estrutura hiperbólica completa do complemento do figure-eight, compatível com a triangulação de dois tetraedros do SnapPy.

A fonte nova principal é Charles Daly, *Computer Assisted Projective Rigidity* (preprint, 2024), §3.1. O artigo constrói o diagrama de colagem dos dois tetraedros, explicita os parâmetros de forma e fornece transformações de Möbius para as colagens. Com isso, obtemos uma base geométrica exata para a próxima etapa. Ainda não localizamos o eixo de \(H\), pois falta realizar o automorfismo simplicial marcado como uma transformação global no desenvolvimento hiperbólico.

## 2. Parâmetros da estrutura completa

Daly escreve os parâmetros dos dois tetraedros ideais como \(z_1,z_2\in\mathbb C\), com partes imaginárias positivas. As equações de arestas do diagrama são:
\[
2\log z_1+\log\frac1{1-z_1}
+\log z_2+2\log\left(1-\frac1{z_2}\right)=2\pi i,
\tag{6}
\]
\[
\log\frac1{1-z_1}+2\log\left(1-\frac1{z_1}\right)
+\log z_2+2\log\frac1{1-z_2}=2\pi i.
\tag{7}
\]
As duas equações de completude da cúspide são as linhas restantes da matriz de colagem do SnapPy.

Na estrutura completa:
\[
\omega=e^{\pi i/3},\qquad z_1=z_2=\omega.
\]
Como
\[
1-\omega=\omega^{-1},\qquad
1-\omega^{-1}=\omega,
\]
cada equação de aresta reduz-se a \(6\log\omega=2\pi i\), com os ramos de logaritmo adotados na construção. Os dois tetraedros são, portanto, regulares ideais; a ordenação do segundo tetraedro é oposta à sua orientação, como também é observado na literatura sobre o invariante de Bloch do \(m004\).

A triangulação canônica do \(m004\) consiste exatamente nesses dois tetraedros ideais. Seu isomorfismo de triangulação decorado no SnapPy é cPcbbbiht_BaCB; a assinatura de isometria é cPcbbbiht.

## 3. Transformações de colagem em coordenadas de \(\partial\mathbb H^3\)

Daly normaliza um tetraedro ideal com vértices:
\[
[0,1,2,3]=[\infty,0,1,z].
\]
No diagrama da Figura 1, as colagens das faces \(D\to D'\) e \(B\to B'\) são geradas por transformações de Möbius \(x\) e \(y\), especificadas por:
\[
\begin{aligned}
x(\infty)&=\infty,\\
x(z_1)&=z_1\left(1-\frac1{z_2}\right),\\
x(1)&=0;
\end{aligned}
\qquad
\begin{aligned}
y(\infty)&=z_1\left(1-\frac1{z_2}\right),\\
y(0)&=0,\\
y(1)&=z_1.
\end{aligned}
\]
Na estrutura completa \(z_1=z_2=\omega\), temos:
\[
z_1\left(1-\frac1{z_2}\right)=\omega^2.
\]

A transformação \(x\) fixa \(\infty\), logo é afim. Pelas condições \(x(1)=0\) e \(x(\omega)=\omega^2\), obtemos:
\[
\boxed{x(w)=w-1.}
\]
A transformação \(y\) fixa \(0\) e tem a forma \(y(w)=aw/(cw+1)\). Das condições \(y(\infty)=\omega^2\) e \(y(1)=\omega\), resulta:
\[
\boxed{y(w)=\frac{w}{1-\omega w}.}
\]
As duas fórmulas foram deduzidas diretamente das três imagens de pontos publicadas por Daly; não são aproximações numéricas.

O terceiro mapa de colagem, de \(C\) a \(C'\), é dado no artigo por:
\[
yx^{-1}y^{-1}x.
\]
Assim, as colagens do desenvolvimento hiperbólico podem ser reconstruídas por transformações de Möbius explícitas.

## 4. Distinção essencial: holonomia versus simetrias do manifold

As transformações \(x,y\) acima são geradores da representação de holonomia:
\[
\rho:\pi_1(m004)\longrightarrow PSL(2,\mathbb C).
\]
Elas identificam pontos do desenvolvimento universal e geram o grupo de deck. Não são os automorfismos externos \(F,H\) do grupo de simetrias do manifold.

Uma isometria de \(m004\) levanta-se a uma isometria de \(\mathbb H^3\) que normaliza o grupo de holonomia. Para determinar o levantamento de \(H\), seria necessário obter uma transformação \(A_H\in\operatorname{Isom}(\mathbb H^3)\) satisfazendo:
\[
A_H\rho(\gamma)A_H^{-1}=\rho(\varphi_H(\gamma))
\]
para os geradores \(\gamma\) do grupo fundamental, onde \(\varphi_H\) é a automorfia induzida por \(H\).

A ação simplicial de \(H\) nos tetraedros, registrada na Etapa 139, fornece a automorfia combinatória \(\varphi_H\), mas ainda não fornece a palavra \(\varphi_H(x)\), \(\varphi_H(y)\) na apresentação de Daly. Sem essa correspondência de geradores e sem o desenvolvimento marcado das faces, não é legítimo identificar \(A_H\) com uma das transformações \(x,y\), nem calcular seu conjunto fixo.

## 5. O que o SnapPy certifica — e o que ainda não entrega

A documentação oficial do SnapPy 3.3.2 estabelece:
- Manifold('m004').symmetry_group() retorna \(D_4\);
- is_full_group() confirma que o grupo completo foi encontrado;
- isometries() retorna a lista detalhada das isometrias, incluindo a ação induzida no cúspide;
- canonical_retriangulation(verified=True) certifica a decomposição canônica;
- para \(m004\), a decomposição canônica tem dois tetraedros ideais;
- K.isomorphisms_to(K) lista as auto-identificações combinatórias da triangulação canônica.

A documentação de SymmetryGroup.isometries() exibe as matrizes de ação periférica (meridiano-longitude) e o comportamento de extensão ao link. Ela não fornece, nessa saída documentada, diretamente a matriz \(4\times4\) de cada isometria como transformação de \(\mathbb H^3\). A representação O31 do HolonomyGroup, por sua vez, fornece matrizes para elementos do grupo fundamental, não automaticamente para simetrias externas.

Portanto, o procedimento correto combina:
1. a lista certificada de isomorfismos da triangulação canônica;
2. a identificação marcada dos vértices e faces em cada tetraedro;
3. as coordenadas ideais \((\infty,0,1,\omega)\) e as colagens explícitas;
4. a reconstrução da transformação hiperbólica que realiza cada isomorfismo;
5. o cálculo do conjunto fixo dessa transformação.

A etapa 4 é o cálculo que falta. A existência e unicidade da extensão geométrica decorrem do caráter canônico da decomposição e da rigidez hiperbólica, mas a matriz ou fórmula explícita precisa ser calculada, não presumida.

## 6. Por que ainda não localizamos o eixo

A involução \(H\) troca os dois tetraedros da triangulação marcada e age nos vértices globais por:
\[
H=(15)(26)(37)(48).
\]
Nas coordenadas locais da Etapa 139, suas restrições são:
\[
H:T_0\to T_1,\quad (0,3,1,2),
\qquad
H:T_1\to T_0,\quad (0,2,3,1).
\]
Esses dados determinam o mapa combinatório, mas não permitem, sozinhos, desenhar o eixo de rotação no espaço hiperbólico. Para isso, é necessário saber como os dois tetraedros estão desenvolvidos no mesmo \(\mathbb H^3\) e qual transformação leva os quatro vértices ideais de um ao outro.

O eixo de uma isometria hiperbólica orientadora de ordem dois é uma geodésica. Seus dois extremos no bordo ideal são os pontos fixos da transformação de Möbius que representa o levantamento. Sem essa transformação, não há base para calcular os extremos do eixo nem sua interseção com o nó.

## 7. Resultado e classificação

- **Demonstrado por fonte primária:** a estrutura completa de \(m004\) é realizada por dois tetraedros ideais regulares, com \(z_1=z_2=\omega=e^{\pi i/3}\).
- **Deduzido exatamente:** as duas colagens geradoras do diagrama de Daly são \(x(w)=w-1\) e \(y(w)=w/(1-\omega w)\).
- **Demonstrado por SnapPy:** o grupo completo de isometrias de \(m004\) é \(D_4\), e a triangulação canônica tem dois tetraedros ideais.
- **Demonstrado conceitualmente:** as simetrias externas devem ser realizadas por transformações que normalizam a holonomia; não são os próprios geradores \(x,y\) da holonomia.
- **Não determinado:** a transformação hiperbólica \(A_H\) que realiza a involução simplicial \(H\).
- **Não determinado:** os dois pontos ideais fixos de \(A_H\), isto é, os extremos do eixo.
- **Não determinado:** a correspondência orientada desse eixo com \(h_1\) ou \(h_2\).
- **Não determinado:** qual dos quatro pontos do toro cusp corresponde ao puncture \(*\).

## 8. Próximo passo

Na Etapa 149, o cálculo deve ser feito no nível dos automorfismos da triangulação canônica, não por tentativa de adivinhar o eixo. O plano é recuperar do SnapPy as oito auto-identificações com seus mapas de tetraedros e permutações locais; cruzar a saída com as colagens da Etapa 138 e com a rotulagem global de Kang–Rubinstein; identificar qual isomorfismo é \(H\); e reconstruir a transformação de Möbius a partir de três vértices ideais desenvolvidos. Uma vez obtida \(A_H\), calcularemos seus pontos fixos e o eixo geodésico.

Nenhuma identificação individual \(H=h_1\) ou \(H=h_2\) será declarada antes desse cálculo.

## 9. Referências

- Charles Daly, *Computer Assisted Projective Rigidity*, preprint, 2024, §3.1, Figura 1, Equações (5)–(12). https://arxiv.org/abs/2408.08405
- SnapPy 3.3.2, “Additional Classes”, classes SymmetryGroup, HolonomyGroup e DirichletDomain. https://snappy.computop.org/additional_classes.html
- SnapPy 3.0.3, “Canonical retriangulation and isometry signature”, certificação da decomposição canônica de m004. https://www.math.uic.edu/t3m/SnapPy/verify_canon.html
- Fominykh, Garoufalidis, Goerner, Tarkaev e Vesnin, “A Census of Tetrahedral Hyperbolic Manifolds”, *Experimental Mathematics*, seção 3 e Exemplo 3.5. https://arxiv.org/abs/1502.00383
- Kang e Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, §5. https://arxiv.org/abs/math/0410541
- Diário de pesquisa, Etapas 138–147.
