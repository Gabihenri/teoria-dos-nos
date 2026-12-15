# Etapa 145 — Auditoria da conjugação e correspondência com \(h_1,h_2\) — 14/12/2026

## 1. Objetivo

A Etapa 144 concluiu, a partir dos automorfismos simpliciais da triangulação, que \(H\) preserva a orientação tridimensional, \(F\) a reverte e que as duas involuções fortes no subgrupo diedral são \(H\) e \(F^2H\). A questão é se essa informação permite identificar a inversão \(h_1\) ou \(h_2\) nos diagramas de Snape.

Nesta etapa, fazemos uma leitura cruzada das definições, do Exemplo 1.1.40, das Figuras 1.6, 1.8 e 1.9 e do Exemplo 1.2.12 da tese. O resultado principal é uma correspondência **como conjunto**, não uma identificação ordenada dos rótulos.

## 2. O que a tese de Snape efetivamente afirma

Há quatro afirmações relevantes na tese:

1. A Definição 1.1.32 e a Definição 1.2.1 exigem que uma strong inversion seja uma involução que **preserva a orientação de \(S^3\)** e reverte a orientação do nó.
2. A equivalência entre \((K,h)\) e \((K',h')\), na Definição 1.2.1, exige um homeomorfismo ambiente **preservador da orientação** que conjugue as involuções.
3. O Exemplo 1.1.40 descreve \(\operatorname{Sym}(4_1)\cong D_4\), com geradores \(r,s\), em que \(r\) tem ordem quatro e cicla as quatro faces da decomposição em tetraedros, enquanto \(s\) troca os dois tetraedros. Os elementos \(s,sr^2\) são as duas involuções fortes.
4. O Exemplo 1.2.12 identifica os diagramas da Figura 1.9 com os dois modelos de Sakuma \(I_1(2;1)\) e \(I_1(-2;-1)\). A discussão do espelho fortemente invertível afirma que os diagramas \((4_1,h_1)\) e \((4_1,h_2)\) da Figura 1.9 são imagens especulares e representam pares fortemente invertíveis distintos.

A tese também afirma, na discussão da Figura 1.6, que as rotações de meia-volta sobre os eixos numerados 2 e 4 são duas strong inversions. Em outro trecho, diz que as duas inversões exibidas nessa figura são equivalentes por conjugação com a simetria periódica.

## 3. Ressalva textual na fonte

A leitura conjunta exige cautela. O texto associa:
- as duas inversões de Figura 1.6 à classe de conjugação no grupo de simetrias;
- a equivalência de pares fortemente invertíveis a conjugação por homeomorfismo que preserva a orientação ambiente;
- os modelos \(h_1,h_2\) da Figura 1.9 a pares distintos, relacionados por espelhamento.

Essas frases não podem ser usadas como se “conjugado no grupo completo” e “equivalente como par fortemente invertível” fossem sinônimos. O próprio critério formal da Definição 1.2.1 exige preservar a orientação de \(S^3\). A conjugação por um elemento que reverte essa orientação não satisfaz o critério.

Além disso, no grupo diedral apresentado no Exemplo 1.1.40, \(r^2\) é central. Portanto, a frase “conjugação pela simetria periódica” não identifica, sem especificar qual elemento e qual ação, o conjugador que troca \(s\) por \(sr^2\). A fonte não fornece, nesse trecho, uma tabela completa dos sinais de orientação dos geradores e de seus representantes geométricos.

**Decisão metodológica:** não corrigimos silenciosamente a tese nem inferimos qual figura contém uma eventual imprecisão. Registramos a ambiguidade e usamos as definições formais e as ações simpliciais verificáveis para os cálculos.

## 4. O cálculo no modelo simplicial marcado

Na Etapa 139, a correspondência marcada com Kang–Rubinstein foi verificada nos oito vértices ideais, quatro pares de faces e 24 tipos de arcos. Ela identifica:
\[
F=(1234)(5876),\qquad H=(15)(26)(37)(48).
\]

A realização simplicial nos dois tetraedros fornece:
\[
\operatorname{sgn}_{S^3}(F)=-1,\qquad
\operatorname{sgn}_{S^3}(H)=+1.
\]
Ou seja, \(F\) reverte a orientação ambiente, enquanto \(H\) a preserva. Como \(H\) reverte a orientação do nó no modelo de strong inversion, \(H\) é uma involução forte.

Das relações
\[
F^4=H^2=1,\qquad HFH=F^{-1}
\]
segue:
\[
FHF^{-1}=F^2H.
\]
Logo, \(F^2H\) também é uma involução forte. A ação de \(F^2\) nos quatro pontos fixos de \(H\) no toro cusp foi determinada na Etapa 139:
\[
(Q_0\ Q_2)(m_4\ m_{11}).
\]

Como \(F\) reverte a orientação ambiente, a conjugação por \(F\) não é uma equivalência admissível entre pares fortemente invertíveis segundo a Definição 1.2.1 de Snape. Ela relaciona o par a seu tipo espelhado.

## 5. Correspondência que podemos afirmar com \(h_1,h_2\)

Para \(4_1=S(5,2)\), a Proposição 1.2.11 e o Exemplo 1.2.12 de Snape dão exatamente dois modelos:
\[
I_1(2;1),\qquad I_1(-2;-1).
\]
A Proposição 1.2.8, citando Sakuma, afirma que um nó hiperbólico com período cíclico 2 admite exatamente duas inversões fortes. O figure-eight está nesse caso.

Assim, a estrutura simplicial fornece o par de involuções fortes \(\{H,F^2H\}\), enquanto a classificação de Sakuma fornece o par \(\{h_1,h_2\}\). A correspondência válida neste estágio é:
\[
\boxed{\{H,F^2H\}\longleftrightarrow\{h_1,h_2\}
=\{I_1(2;1),I_1(-2;-1)\}.}
\]

Não temos uma identificação ordenada:
\[
H\stackrel{?}{=}h_1
\quad\text{ou}\quad
H\stackrel{?}{=}h_2.
\]
Para resolver isso, precisamos de um mapa geométrico que preserve a orientação ambiente e compare o eixo fixo de \(H\), com sua orientação e sua posição em relação ao nó, com o eixo representado em cada diagrama da Figura 1.9. A simples correspondência de grupos não contém essa marcação.

## 6. Consequência para a escolha do puncture

A distinção entre \(H\) e \(F^2H\) é anterior à escolha de um extremo especial no tangle quociente. Mesmo que a próxima etapa identifique \(H\) com \(h_1\) ou \(h_2\), ainda será necessário transportar:
1. o eixo fixo orientado da strong inversion;
2. a escolha de uma das duas semirretas do eixo;
3. a fronteira do tangle quociente com os quatro extremos;
4. a convenção noroeste de Lewark–Zibrowius.

Portanto, a identificação da inversão não determina automaticamente o puncture \(*\). Ela apenas seleciona qual dos dois tangles quocientes e qual parametrização marcada devem ser transportados.

## 7. Resultado e classificação

- **Demonstrado no modelo simplicial:** \(H\) preserva a orientação ambiente e é uma strong inversion.
- **Demonstrado no modelo simplicial:** \(F\) reverte a orientação ambiente e conjuga \(H\) a \(F^2H\).
- **Demonstrado algebricamente:** as duas involuções fortes são \(\{H,F^2H\}\).
- **Demonstrado pela classificação de Sakuma/Snape:** para \(S(5,2)\), os dois modelos são \(I_1(2;1)\) e \(I_1(-2;-1)\).
- **Correspondência estabelecida apenas como conjunto:** \(\{H,F^2H\}\leftrightarrow\{h_1,h_2\}\).
- **Não determinado:** qual dos dois automorfismos simpliciais é \(h_1\) e qual é \(h_2\).
- **Não determinado:** qual eixo orientado e qual direção de Sakuma são usados na entrada específica do kht++.
- **Não determinado:** qual ponto entre \(Q_0,Q_2,m_4,m_{11}\) é o puncture \(*\).

## 8. Próximo passo

A Etapa 146 deve abandonar a comparação apenas abstrata de geradores e construir uma comparação geométrica orientada. O caminho mais promissor é recuperar as coordenadas/realização da triangulação ideal de \(m004\), localizar o conjunto fixo de \(H\) no espaço hiperbólico e comparar a projeção do eixo no modelo de tangle com os diagramas \(I_1(2;1)\) e \(I_1(-2;-1)\). Se a realização geométrica não estiver disponível nas fontes, a conclusão correta será manter os rótulos \(h_1,h_2\) não identificados.

## 9. Referências

- M. Snape, *Homological Invariants of Strongly Invertible Knots*, PhD thesis, University of Glasgow, 2018, Definitions 1.1.32 and 1.2.1; Example 1.1.40; Figures 1.6, 1.8 and 1.9; Propositions 1.2.8 and 1.2.11; Example 1.2.12. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf
- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (1985), Proposition 3.6.
- E. Kang e J. H. Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, *Geometry & Topology Monographs* 7 (2004), §5, Figuras 6–9 e Tabela 1. https://arxiv.org/abs/math/0410541
- Diário de pesquisa, Etapas 138–144.
