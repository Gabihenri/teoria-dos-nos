# Etapa 138 — Colagens m004 e classes de vértices do link cusp — 14/12/2026

## 1. Fonte dos dados de colagem

A discussão técnica “Computing attaching maps in triangulation with SnapPy”, no MathOverflow, contém o conteúdo do arquivo gerado por:
\[
M=\operatorname{Manifold}(\texttt{'m004'}),\qquad M.save(\texttt{"tri.txt"}).
\]
A resposta transcreve os dois blocos de dados dos tetraedros e explicita duas verificações de leitura:
- face 0 de \(T_0\) cola à face 0 de \(T_1\), com \(1\mapsto1,2\mapsto3,3\mapsto2\);
- face 1 de \(T_0\) cola à face 2 de \(T_1\), com \(0\mapsto1,2\mapsto3,3\mapsto0\).

Fonte: Sam Nead, resposta em MathOverflow, “Computing attaching maps in triangulation with SnapPy”, 8/12/2025, linhas 109–150. https://mathoverflow.net/questions/501046/computing-attaching-maps-in-triangulation-with-snappy/504773

A documentação oficial do SnapPy confirma que m004 é o complemento do figure-eight e que a assinatura cPcbbbiht_BaCB reconstrói uma triangulação combinatoriamente isomorfa. A assinatura decorada também registra dados periféricos. https://snappy.computop.org/triangulation.html

## 2. As quatro colagens

Convenção: a face \(i\) de um tetraedro é a face oposta ao vértice \(i\). As cadeias de quatro dígitos no arquivo SnapPea codificam a imagem dos vértices \(0,1,2,3\), nessa ordem.

Os dados do primeiro bloco do arquivo dão:
\[
\begin{array}{c|c|c}
\text{face em }T_0&\text{face em }T_1&\text{permutação}\\\hline
0&0&0132\\
1&2&1230\\
2&1&2310\\
3&3&2103
\end{array}
\]

Explicitamente:
\[
\begin{aligned}
p_0&=(0\mapsto0,\ 1\mapsto1,\ 2\mapsto3,\ 3\mapsto2),\\
p_1&=(0\mapsto1,\ 1\mapsto2,\ 2\mapsto3,\ 3\mapsto0),\\
p_2&=(0\mapsto2,\ 1\mapsto3,\ 2\mapsto1,\ 3\mapsto0),\\
p_3&=(0\mapsto2,\ 1\mapsto1,\ 2\mapsto0,\ 3\mapsto3).
\end{aligned}
\]
Em cada caso, o vértice oposto à face de origem é enviado ao vértice oposto à face de destino. As restrições de \(p_i\) às três faces coincidem com as colagens.

Os dois primeiros casos coincidem com as verificações textuais publicadas na resposta do MathOverflow. Os dois últimos são leitura direta das cadeias 2310 e 2103 do mesmo arquivo transcrito.

## 3. Construção das classes de vértices do link

Cada tetraedro tem quatro vértices truncados. Denotamos por
\[
(t,v,w),\quad t\in\{0,1\},\quad v,w\in\{0,1,2,3\},\ v\ne w,
\]
o canto do triângulo truncado no vértice \(v\) correspondente à aresta original \(vw\) do tetraedro \(T_t\).

Uma colagem de face \(p_i\) identifica os cantos
\[
(0,a,b)\sim(1,p_i(a),p_i(b))
\]
para todos os pares ordenados distintos \(a,b\) entre os três vértices da face \(i\).

Aplicando as quatro colagens, obtemos exatamente quatro classes de equivalência de cantos:

\[
\begin{aligned}
Q_0=\{&
(0,0,1),(0,3,1),(0,3,2),\\
&(1,0,3),(1,2,1),(1,2,3)\},\\[2mm]
Q_1=\{&
(0,0,2),(0,0,3),(0,1,2),\\
&(1,1,0),(1,1,3),(1,2,0)\},\\[2mm]
Q_2=\{&
(0,1,0),(0,1,3),(0,2,3),\\
&(1,1,2),(1,3,0),(1,3,2)\},\\[2mm]
Q_3=\{&
(0,2,0),(0,2,1),(0,3,0),\\
&(1,0,1),(1,0,2),(1,3,1)\}.
\end{aligned}
\]

Cada classe tem seis representantes. A soma é \(4\cdot6=24\), exatamente o número total de cantos dos oito triângulos truncados.

## 4. Verificação celular independente

Os oito triângulos truncados fornecem:
\[
F=8.
\]
Há 24 lados antes das identificações; as quatro colagens de faces identificam os lados em pares:
\[
E=24/2=12.
\]
A relação de equivalência acima produz quatro classes de vértices:
\[
V=4.
\]
Logo:
\[
\chi=V-E+F=4-12+8=0.
\]
O resultado é compatível com um toro. A contagem confirma a Etapa 136 e agora é sustentada por uma lista explícita das classes de cantos.

## 5. O que foi e o que não foi determinado

**Determinado nesta etapa:**
- as quatro colagens de faces de \(T_0\) com \(T_1\);
- as quatro permutações de vértices associadas;
- as quatro classes de vértices do link truncado;
- a contagem celular \((V,E,F)=(4,12,8)\).

**Ainda não determinado:**
- a identificação marcada entre os vértices locais \(T_0,T_1\) e os vértices globais \(1,\ldots,8\) de Kang–Rubinstein;
- o automorfismo simplicial do link que representa exatamente a involução \(h=(15)(26)(37)(48)\) nessa rotulagem;
- a localização dos quatro pontos fixos da realização de \(h\) no toro;
- a ação de \(f^2\) nesses quatro pontos e a correspondência com os extremos do tangle.

As colagens resolvem a reconstrução do complexo celular, mas não resolvem automaticamente o problema de marcar a simetria. A triangulação SnapPy pode ser combinatoriamente isomorfa à de Kang–Rubinstein sem que a identificação dos vértices esteja escolhida.

## 6. Próxima etapa

A Etapa 139 deve reconstruir também as classes dos lados do link e, em seguida, procurar automorfismos simpliciais do complexo celular que realizem as simetrias periféricas. A correspondência com \(h\) deve ser imposta por uma conjugação marcada ou validada pelas ações já publicadas nos 24 tipos de arcos \(A_i,B_i,C_i,D_i\). Não basta selecionar um automorfismo que tenha a mesma ordem.

## 7. Referências

- S. Nead, resposta em “Computing attaching maps in triangulation with SnapPy”, MathOverflow, 8/12/2025. https://mathoverflow.net/questions/501046/computing-attaching-maps-in-triangulation-with-snappy/504773
- Documentação SnapPy 3.3.2, “Triangulation”. https://snappy.computop.org/triangulation.html
- E. Kang e J. H. Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, *Geometry & Topology Monographs* 7 (2004), §5.
- Diário de pesquisa, Etapas 133–137.
