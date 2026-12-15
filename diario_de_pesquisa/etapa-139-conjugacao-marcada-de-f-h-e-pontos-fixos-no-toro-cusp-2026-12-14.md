# Etapa 139 — Conjugação marcada de f,h e pontos fixos no toro cusp — 14/12/2026

## 1. Resultado central

Combinando as colagens SnapPea de \(m004\) (Etapa 138) com as permutações de \(f,h\) publicadas por Kang–Rubinstein, construímos um isomorfismo simplicial marcado entre as duas rotulagens. A correspondência não é escolhida apenas pela equivalência topológica: ela é verificada simultaneamente nas oito pontas ideais, nos quatro pares de faces e nos 24 tipos de arcos \(A_i,B_i,C_i,D_i\).

Isso identifica a involução local calculada no link cusp com a involução específica
\[
h=(15)(26)(37)(48)
\]
de Kang–Rubinstein. Consequentemente, os quatro pontos fixos de \(h\) no toro periférico podem ser localizados explicitamente no complexo celular reconstruído.

## 2. Dados SnapPea usados

Mantemos a convenção da Etapa 138: face \(i\) é oposta ao vértice \(i\), e as colagens de \(T_0\) em \(T_1\) são:
\[
\begin{array}{c|c|c}
i&j&p_i(0)p_i(1)p_i(2)p_i(3)\\\hline
0&0&0132\\
1&2&1230\\
2&1&2310\\
3&3&2103
\end{array}
\]

A fonte transcreve o arquivo SnapPea de \(m004\), e a documentação SnapPy confirma a assinatura decorada \(cPcbbbiht\_BaCB\) como uma triangulação combinatoriamente isomorfa. As permutações completas estão no registro da Etapa 138.

## 3. Automorfismos simpliciais explícitos

Defina \(F\) como o automorfismo que preserva os dois tetraedros e atua nos vértices locais por:
\[
q_0^F=(1,2,3,0),\qquad q_1^F=(2,3,1,0).
\]
Defina \(H\) como o automorfismo que troca os tetraedros e atua por:
\[
q_0^H=(0,3,1,2),\qquad q_1^H=(0,2,3,1).
\]
Aqui cada tupla lista as imagens dos vértices locais \(0,1,2,3\), nessa ordem. Verificando as quatro colagens, cada mapa leva faces coladas a faces coladas e comuta com as respectivas aplicações de colagem.

A ação de \(F\) nos quatro pares de faces é:
\[
0\mapsto1\mapsto2\mapsto3\mapsto0.
\]
A ação de \(H\) é:
\[
0\mapsto0,\quad 1\leftrightarrow3,\quad 2\mapsto2.
\]
As composições satisfazem:
\[
F^4=H^2=1,\qquad HFH=F^{-1}.
\]

## 4. Isomorfismo marcado com os rótulos de Kang–Rubinstein

A correspondência entre os oito vértices ideais globais de Kang–Rubinstein e os vértices locais SnapPea é:
\[
\begin{array}{c|c}
\text{rótulo K--R}&\text{vértice local}\\\hline
1&(T_0,2)\\
2&(T_0,3)\\
3&(T_0,0)\\
4&(T_0,1)\\
5&(T_1,1)\\
6&(T_1,2)\\
7&(T_1,0)\\
8&(T_1,3)
\end{array}
\]
Sob essa bijeção:
\[
F=(1234)(5876),\qquad H=(15)(26)(37)(48),
\]
exatamente as permutações publicadas por Kang–Rubinstein.

A correspondência dos quatro pares de faces com as letras da Figura 8/Tabela 1 é:
\[
A\leftrightarrow0,\qquad C\leftrightarrow1,\qquad
B\leftrightarrow2,\qquad D\leftrightarrow3.
\]
Os conjuntos de vértices incidentes a cada face coincidem:
\[
\begin{aligned}
A&:\{1,2,4,5,6,8\},\\
B&:\{2,3,4,6,7,8\},\\
C&:\{1,2,3,5,7,8\},\\
D&:\{1,3,4,5,6,7\}.
\end{aligned}
\]
Eles são precisamente os índices existentes para cada letra na Tabela 1.

Cada arco \(X_i\) é identificado com o lado da célula triangular truncada no vértice local correspondente ao rótulo \(i\), pertencente ao par de faces indicado por \(X\). Aplicando \(F,H\) a esses 24 lados, recuperamos todas as permutações publicadas para \(f,h\) na Figura 8/Tabela 1. A verificação foi feita nos 24 símbolos, não apenas no tipo de ciclo.

Portanto, \(H\) é a realização simplicial marcada da involução \(h\) de Kang–Rubinstein, e \(F\) realiza \(f\).

## 5. Ação de H no link cusp

Usamos as classes de cantos \(Q_0,\ldots,Q_3\) calculadas na Etapa 138. A ação de \(H\) é:
\[
Q_0\mapsto Q_0,\qquad Q_1\leftrightarrow Q_3,\qquad Q_2\mapsto Q_2.
\]
Logo, dois vértices do link são pontos fixos:
\[
Q_0,\quad Q_2.
\]

Para explicitar as arestas, denotamos por \(S_k\) as doze classes de lados, na ordem de enumeração da reconstrução combinatória. As duas classes invariantes por \(H\) são:
\[
\begin{aligned}
S_4&:\ (T_0,1;\{0,3\})\sim(T_1,3;\{0,2\}),\\
S_{11}&:\ (T_0,3;\{1,2\})\sim(T_1,2;\{1,3\}).
\end{aligned}
\]
Ambas são laços no complexo celular:
- os dois extremos de \(S_4\) pertencem à classe \(Q_2\);
- os dois extremos de \(S_{11}\) pertencem à classe \(Q_0\).

O mapa \(H\) preserva cada uma dessas arestas como conjunto, mas troca seus dois extremos no parâmetro da aresta. Assim, cada uma contém exatamente um ponto fixo interior: seu ponto médio. Denotamos esses pontos por \(m_4,m_{11}\).

Nenhuma das oito faces triangulares é preservada por \(H\), pois \(H\) troca \(T_0\) e \(T_1\). As outras dez classes de arestas são permutadas em pares. Portanto, não há outros pontos fixos.

Concluímos:
\[
\boxed{\operatorname{Fix}(H)=\{Q_0,Q_2,m_4,m_{11}\}.}
\]
A realização PL da involução tem exatamente quatro pontos fixos isolados no toro cusp.

## 6. Ação de F² nos quatro pontos fixos

A composição \(F^2\) atua nos vértices do link por:
\[
Q_0\leftrightarrow Q_2,\qquad Q_1\leftrightarrow Q_3.
\]
Nas classes de arestas, \(F^2\) troca \(S_4\) e \(S_{11}\). Como é simplicial, leva o ponto médio de uma aresta ao ponto médio da imagem. Logo:
\[
m_4\leftrightarrow m_{11}.
\]
A ação no conjunto fixo de \(H\) é, portanto:
\[
\boxed{F^2|_{\operatorname{Fix}(H)}
=(Q_0\ Q_2)(m_4\ m_{11}).}
\]
É a dupla transposição prevista pela ação periférica de meia longitude obtida na Etapa 133.

## 7. Confronto com o modelo afim periférico

A Etapa 133 encontrou, no toro periférico, o modelo:
\[
f^2(x,y)=(x,y+\tfrac12),
\]
e a involução \(h\) com quatro pontos fixos. A ação de \(f^2\) nesses pontos é uma dupla transposição, preservando a coordenada meridiana e deslocando a coordenada longitudinal por meia volta.

A permutação calculada aqui,
\[
(Q_0\ Q_2)(m_4\ m_{11}),
\]
é exatamente do tipo esperado. A correspondência entre \(F,H\) e \(f,h\) foi fixada pelos dados marcados dos oito vértices e dos 24 arcos, de modo que não é uma coincidência apenas de ordem ou de tipo de ciclo.

## 8. Resultado e classificação

- **Determinado:** isomorfismo simplicial marcado entre a triangulação SnapPea de \(m004\) e a rotulagem de Kang–Rubinstein.
- **Determinado:** \(F,H\) realizam exatamente as permutações \(f,h\) publicadas, incluindo a ação nos 24 tipos de arcos.
- **Determinado:** os quatro pontos fixos de \(h\) no toro cusp são os vértices \(Q_0,Q_2\) e os pontos médios \(m_4,m_{11}\) de duas arestas laço.
- **Determinado:** \(f^2\) permuta esses quatro pontos em dois pares.
- **Compatível e confirmado:** a ação de meia longitude da Etapa 133.
- **Ainda não determinado:** qual desses quatro pontos é o puncture especial \(*\) usado na construção de KWZ; a triangulação e a conjugação marcada não recuperam, sozinhas, essa escolha de puncture.
- **Ainda não determinado:** qual direção de Sakuma específica foi escolhida na parametrização de KWZ.

## 9. Próxima etapa

A Etapa 140 deve transportar os quatro pontos fixos para o quociente do toro pela involução e relacioná-los aos quatro extremos do tangle. Em seguida, deve auditar se os dados publicados por KWZ ou pelo atlas kht++ distinguem um desses extremos como puncture especial. Não se deve inferir o puncture apenas da orientação superior/inferior dos fios ou da simetria do diagrama.

## 10. Referências

- S. Nead, resposta em “Computing attaching maps in triangulation with SnapPy”, MathOverflow, 8/12/2025. https://mathoverflow.net/questions/501046/computing-attaching-maps-in-triangulation-with-snappy/504773
- Documentação SnapPy 3.3.2, “Triangulation”. https://snappy.computop.org/triangulation.html
- E. Kang e J. H. Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, *Geometry & Topology Monographs* 7 (2004), §5, Figuras 6–9 e Tabela 1. https://arxiv.org/abs/math/0410541
- Diário de pesquisa, Etapas 133–138.
