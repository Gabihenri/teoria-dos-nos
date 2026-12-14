# Reconstrução da álgebra do quiver (5.1) e regra de tradução geométrica — 14/12/2026

**Classificação:** transcrição verificada da fonte primária e formalização da regra de tradução. Não é uma reconstrução inventada dos rótulos de subarcos específicos; para estes ainda é necessário escolher e seguir um subarco concreto da curva.

## 1. Fonte e leitura direta

Inspecionamos visualmente a página 270 do PDF de Lewark–Zibrowius, equação (5.1), e a página 271, Figura 12(b), além do texto HTML correspondente (seção 5.1, linhas relativas à construção da multicurva).

A álgebra é o quiver com dois vértices, denotados \(\bullet\) e \(\circ\), dois loops \(D_\bullet,D_\circ\) e duas setas entre os vértices, \(S_\bullet,S_\circ\), com relações
\[
\mathcal B=
\Bbbk Q\big/
\left(
D_\bullet S_\circ=0=S_\circ D_\circ,\quad
D_\circ S_\bullet=0=S_\bullet D_\bullet
\right).
\]
Os autores definem os elementos agregados
\[
D=D_\circ+D_\bullet,\qquad
S=S_\circ+S_\bullet.
\]
Os idempotentes constantes são \(\iota_\bullet\) e \(\iota_\circ\). A convenção explícita é ler os produtos da álgebra da direita para a esquerda.

A graduação quântica é
\[
q(D_\bullet)=q(D_\circ)=-2,\qquad
q(S_\bullet)=q(S_\circ)=-1,
\]
e a graduação homológica de \(\mathcal B\) é zero. Um diferencial de complexo aumenta a graduação homológica em 1 e preserva a graduação quântica, de modo que, para uma seta \(x\xrightarrow{a}y\),
\[
q(y)+q(a)-q(x)=0,\qquad h(y)-h(x)=1.
\]

## 2. Como a Figura 12(b) usa o quiver

A incorporação do quiver na esfera tem os vértices nos dois tipos de interseção com a parametrização:
- interseção com o arco cinzento superior: objeto \(\circ\);
- interseção com o arco cinzento esquerdo: objeto \(\bullet\).

Se \(\gamma\) é uma curva imersa transversal à parametrização e em posição de interseção mínima, cada subarco \(\alpha:[a_0,a_1]\to S^2_{4,*}\) que não encontra a parametrização no interior e a encontra apenas nos extremos determina uma seta no complexo:
\[
\alpha(a_0)\xrightarrow{b_\alpha}\alpha(a_1)
\quad\text{ou}\quad
\alpha(a_1)\xrightarrow{b_\alpha}\alpha(a_0).
\]
O elemento \(b_\alpha\in\mathcal B\) e a direção da seta são determinados pelo caminho único no quiver embutido que é homotópico a \(\alpha\) relativamente à parametrização.

A palavra “único” aqui pertence ao modelo do quiver embutido e à homotopia relativa à parametrização. Não significa que qualquer classe de \(\pi_1(S^2\setminus P)\) tenha automaticamente uma única palavra em \(D,S\). Os rótulos \(D,S\) são elementos da álgebra com idempotentes e relações, não meridianos.

## 3. Verificação numérica que a própria fonte fornece

Para a curva azul \(\widetilde{\mathrm{BN}}_a(T_a)\) da Figura 12(a), o Exemplo 5.3 informa:
- três interseções com o arco esquerdo (tipo \(\bullet\));
- seis interseções com o arco superior (tipo \(\circ\)).

Logo, o complexo correspondente tem nove geradores: três do tipo \(\bullet\) e seis do tipo \(\circ\). A Figura 12(c) mostra a tradução parcial em setas do complexo. Isto constitui um teste concreto da regra de contagem de objetos, mas ainda não fornece, sem uma leitura individual dos segmentos azuis, a lista completa de rótulos e direções.

## 4. O que podemos e não podemos concluir agora

Podemos fixar sem ambiguidade:
1. os dois tipos de vértice e os dois tipos de seta;
2. as relações quadráticas da álgebra;
3. a convenção de leitura da direita para a esquerda;
4. a correspondência entre tipo de interseção e objeto do complexo;
5. a regra geométrica que determina o rótulo e a direção de cada diferencial.

Não podemos ainda atribuir palavras específicas a \(\alpha_1,\alpha_2\), porque esses símbolos não são introduzidos pelos autores e nenhum subarco particular foi definido por tais nomes. O próximo cálculo legítimo é escolher um subarco concreto da curva azul, marcar seus extremos na parametrização e seguir o caminho homotópico correspondente no quiver. Só então registraremos seu elemento \(b_\alpha\) e a direção.

## 5. Fontes

L. Lewark e C. Zibrowius, “Rasmussen invariants of Whitehead doubles and other satellites”, *Journal für die reine und angewandte Mathematik* 816 (2024), 241–296, DOI 10.1515/crelle-2024-0061:
- p. 270, equação (5.1), convenção de produto, graduação e Exemplo 5.1;
- p. 271, Figura 12(b) e regra de tradução geométrica;
- p. 272, Exemplo 5.3, contagem de três geradores \(\bullet\) e seis geradores \(\circ\).

Links de consulta:
- HTML: https://www.degruyterbrill.com/document/doi/10.1515/crelle-2024-0061/html
- PDF: https://www.degruyterbrill.com/document/doi/10.1515/crelle-2024-0061/pdf?licenseType=open-access#page=30

Estudo em andamento; sem alegação de originalidade ou prioridade; bibliografia preliminar. A notação \(\alpha_1,\alpha_2\) permanece reservada a caminhos que venham a ser definidos explicitamente neste estudo.
