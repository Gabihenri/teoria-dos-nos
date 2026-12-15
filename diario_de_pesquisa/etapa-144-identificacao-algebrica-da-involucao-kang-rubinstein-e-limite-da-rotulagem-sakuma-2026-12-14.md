# Etapa 144 — Identificação algébrica da involução Kang–Rubinstein e limite da rotulagem Sakuma — 14/12/2026

## 1. Objetivo

A Etapa 143 deixou em aberto se a involução \(H\) reconstruída na triangulação SnapPea/Kang–Rubinstein corresponde à primeira ou à segunda inversão forte de Sakuma para o figure-eight. Nesta etapa, auditamos a orientação dos automorfismos simpliciais e comparamos as apresentações dos grupos de simetria em Kang–Rubinstein, Snape e Sakuma.

O resultado é uma identificação estrutural mais precisa: \(H\) é uma involução forte que troca os dois tetraedros, enquanto \(F\) é uma simetria de ordem quatro que inverte a orientação ambiente. A outra inversão forte é \(F^2H\). Entretanto, as fontes não fornecem a identificação geométrica marcada que diria qual delas é \(h_1\) e qual é \(h_2\) na Figura 1.9 de Snape.

## 2. Orientação da triangulação e paridade dos automorfismos

Na Etapa 138, as quatro colagens entre \(T_0\) e \(T_1\) foram transcritas como:
\[
\begin{array}{c|c|c}
\text{face de }T_0&\text{face de }T_1&\text{permutação}\\\hline
0&0&0132\\
1&2&1230\\
2&1&2310\\
3&3&2103
\end{array}
\]

A condição de orientabilidade aplicada a essas colagens permite escolher orientações coerentes iguais para os tetraedros \(T_0,T_1\), quando ambos são ordenados pelos vértices locais \(0,1,2,3\). Em particular, as permutações induzidas nas faces satisfazem a condição de reversão da orientação de fronteira exigida para colar dois tetraedros orientados.

Os automorfismos da Etapa 139 são:
\[
\begin{aligned}
F|_{T_0}&=(1,2,3,0),&
F|_{T_1}&=(2,3,1,0),\\
H:T_0&\to T_1,\quad (0,3,1,2),&
H:T_1&\to T_0,\quad (0,2,3,1).
\end{aligned}
\]

A permutação \((1,2,3,0)\) é um 4-ciclo, portanto ímpar. A permutação \((0,3,1,2)\) tem duas inversões, portanto é par. Como \(F\) preserva cada tetraedro e \(H\) troca os tetraedros, mas a orientação escolhida nos dois tetraedros é a mesma, concluímos:
- \(F\) reverte a orientação tridimensional;
- \(H\) preserva a orientação tridimensional.

O mesmo teste no outro tetraedro confirma os sinais. Logo:
\[
\operatorname{sgn}_{3D}(F)=-1,\qquad
\operatorname{sgn}_{3D}(H)=+1.
\]

As relações já verificadas na Etapa 139 são:
\[
F^4=H^2=1,\qquad HFH=F^{-1}.
\]

Assim, \(H\) é uma involução de ordem dois que preserva a orientação do exterior e cuja extensão ao par nó-exterior é a strong inversion correspondente. \(F\) é uma simetria de ordem quatro que reverte a orientação ambiente.

## 3. Comparação com a apresentação de Snape

No Exemplo 1.1.40, Snape descreve o grupo de simetrias do figure-eight como \(D_4\), gerado por:
- \(r\), de ordem quatro, que cicla as quatro faces da decomposição em tetraedros;
- \(s\), de ordem dois, que troca os dois tetraedros.

Snape classifica \(r,r^3\) como simetrias anfiquirais positivas de ordem quatro, \(r^2\) como período dois, \(s,sr^2\) como as duas strong inversions e \(sr,sr^3\) como simetrias anfiquirais negativas de ordem dois.

A comparação combinatória é:
\[
F\longleftrightarrow r,\qquad H\longleftrightarrow s,
\]
até as escolhas de geradores e convenções de composição. A correspondência é sustentada por duas propriedades geométricas simultâneas:
1. \(F\) tem ordem quatro e cicla os quatro pares de faces;
2. \(H\) tem ordem dois e troca os dois tetraedros.

Portanto, o segundo elemento da classe de strong inversions é:
\[
F^2H\longleftrightarrow r^2s=sr^2.
\]
A relação \(HFH=F^{-1}\) garante que \(F^2H\) também é uma involução. Como \(F^2\) preserva a orientação ambiente, \(F^2H\) também preserva a orientação ambiente.

Isso estabelece a estrutura do par de inversões fortes no grupo, sem ainda atribuir a etiqueta \(h_1\) ou \(h_2\).

## 4. Comparação com a classificação de Sakuma para \(S(5,2)\)

Sakuma considera o nó 2-bridge \(K(p,q)\) e, no caso \(q^2\not\equiv1\pmod p\), obtém duas inversões fortes:
\[
I_1(a_1,a_3,\ldots;a_2/2,a_4/2,\ldots)
\]
e
\[
I_1(-a_n,-a_{n-2},\ldots;-a_{n-1}/2,-a_{n-3}/2,\ldots).
\]

Para o figure-eight:
\[
K=S(5,2),\qquad \frac52=[2,2],\qquad 2^2=4\not\equiv1\pmod5.
\]
Logo, as duas formas de Sakuma são:
\[
I_1(2;1),\qquad I_1(-2;-1).
\]

Snape, Exemplo 1.2.12, confirma que os dois diagramas da Figura 1.9 são precisamente os modelos associados à expansão \([2,2]\), e nomeia as duas inversões como \((4_1,h_1)\) e \((4_1,h_2)\). O atlas kht++ também apresenta dois arquivos separados, 4_1-1 e 4_1-2, como simetria 1 e simetria 2 de Sakuma.

A documentação e as figuras consultadas permitem relacionar o conjunto dos dois exemplos do atlas ao conjunto \(\{I_1(2;1),I_1(-2;-1)\}\). Contudo, não foi encontrada uma declaração textual que associe, de maneira inequívoca e com a mesma orientação de diagrama, o gerador simplicial \(H\) ao primeiro ou ao segundo modelo da Figura 1.9.

## 5. Por que a conjugação no grupo completo não resolve a etiqueta

No grupo diedral:
\[
FHF^{-1}=F^2H.
\]
Assim, \(H\) e \(F^2H\) são conjugados no grupo completo \(D_4\).

Mas \(F\) reverte a orientação ambiente. A conjugação por \(F\) não é, portanto, uma equivalência admissível entre pares fortemente invertíveis quando a equivalência exige homeomorfismo ambiente que preserva a orientação de \(S^3\).

Essa distinção é exatamente relevante para o figure-eight. Snape observa que as duas inversões são distintas como pares fortemente invertíveis, embora seus diagramas possam aparecer como imagens especulares. Sakuma também distingue a equivalência orientada de pares \((K,h)\) e a operação de tomar o espelho fortemente invertível.

Portanto, não é válido dizer que \(H\) corresponde a \(h_1\) apenas porque \(H\) e \(F^2H\) são conjugados no grupo diedral completo. A orientação do conjugador importa.

## 6. Resultado e classificação

- **Demonstrado:** na triangulação marcada, \(F\) reverte a orientação do exterior e \(H\) a preserva.
- **Demonstrado:** \(H\) é uma strong inversion; \(F^2H\) é a outra involução forte no grupo \(D_4\).
- **Demonstrado:** \(F\) corresponde estruturalmente ao gerador de ordem quatro que cicla as faces, e \(H\) ao gerador de ordem dois que troca os tetraedros.
- **Demonstrado:** as duas formas de Sakuma para \(S(5,2)\) são \(I_1(2;1)\) e \(I_1(-2;-1)\).
- **Demonstrado:** a conjugação entre as duas involuções fortes usa uma simetria que reverte a orientação ambiente; ela não identifica os pares como equivalentes orientados.
- **Não determinado:** se \(H\) é a inversão \(h_1\) ou \(h_2\) de Snape, ou seja, qual das formas \(I_1(2;1)\) e \(I_1(-2;-1)\) corresponde ao automorfismo simplicial \(H\).
- **Não determinado:** a correspondência entre essa etiqueta e o puncture especial \(*\) de KWZ.

## 7. Próximo passo

A Etapa 145 deve procurar uma identificação geométrica orientada entre:
1. o eixo de \(H\) na realização geométrica da triangulação ideal;
2. os eixos numerados 2 e 4 na Figura 1.6 de Snape;
3. os diagramas \(h_1,h_2\) da Figura 1.9;
4. os dois diagramas de entrada kht++ 4_1-1 e 4_1-2.

A comparação precisa preservar a orientação de \(S^3\). Se as figuras não fornecerem informação suficiente, deve-se procurar uma realização explícita das isometrias na bola hiperbólica ou no modelo de tetraedros ideais, calculando a ação no eixo fixo e nos vértices truncados. Não atribuir \(h_1\) ou \(h_2\) com base apenas na ordem dos geradores.

## 8. Referências

- E. Kang e J. H. Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, *Geometry & Topology Monographs* 7 (2004), §5, Figuras 6–9 e Tabela 1. https://arxiv.org/abs/math/0410541
- M. Snape, *Homological Invariants of Strongly Invertible Knots*, PhD thesis, University of Glasgow, 2018, Example 1.1.40, Figures 1.6–1.9, Example 1.2.12. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf
- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (1985), Proposition 3.6. https://math.cs.kitami-it.ac.jp/~kouno/paper/Sakuma1985.pdf
- kht++, exemplos 4_1-1 e 4_1-2. https://github.com/cbz20/khtpp
- Diário de pesquisa, Etapas 138–143.
