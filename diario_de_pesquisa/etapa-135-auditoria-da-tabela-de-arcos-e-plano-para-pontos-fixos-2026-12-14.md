# Etapa 135 — Auditoria da tabela de arcos e plano para localizar os pontos fixos — 14/12/2026

## 1. Motivação e correção de leitura

A etapa verifica diretamente a Tabela 1 de Kang–Rubinstein no PDF original, p. 254, após uma ressalva equivocada feita durante a conversa. A ressalva confundiu a imagem de \(L\) por \(f\) com sua imagem por \(f^2\).

A leitura correta é:
\[
L=A_1C_5B_3D_7,
\qquad
f(L)=C_2B_8D_4A_6.
\]
Aplicando \(f\) mais uma vez:
\[
f^2(L)=B_3D_7A_1C_5.
\]
A última palavra é uma rotação cíclica de duas posições da palavra de \(L\), logo representa a mesma curva orientada no modelo combinatório da Figura 9. Portanto, a verificação registrada na Etapa 134 estava correta. A presente etapa documenta a conferência e retira a ressalva oral equivocada.

Fonte primária: Kang–Rubinstein, PDF original, p. 254, Tabela 1 e parágrafo imediatamente abaixo. https://arxiv.org/pdf/math/0410541

## 2. Transcrição auditada da Tabela 1

Para o primeiro bloco, os autores dão:
\[
\begin{array}{c|rrrrrrrrrrrr}
 &A_1&A_2&A_4&B_2&B_3&B_4&C_1&C_2&C_3&D_1&D_3&D_4\\
f&C_2&C_3&C_1&D_3&D_4&D_1&B_2&B_3&B_4&A_2&A_4&A_1\\
h&A_5&A_6&A_8&B_6&B_7&B_8&D_5&D_6&D_7&C_5&C_7&C_8
\end{array}
\]
e para o segundo:
\[
\begin{array}{c|rrrrrrrrrrrr}
 &A_5&A_6&A_8&B_6&B_7&B_8&C_5&C_7&C_8&D_5&D_6&D_7\\
f&C_8&C_5&C_7&D_5&D_6&D_7&B_8&B_6&B_7&A_8&A_5&A_6\\
h&A_1&A_2&A_4&B_2&B_3&B_4&D_1&D_3&D_4&C_1&C_2&C_3
\end{array}
\]

A tabela contém 24 tipos de arco. Os rótulos são arcos normais na triangulação do toro periférico: a letra identifica a face que contém o arco e o índice identifica o vértice cortado.

## 3. Composição f² recalculada

Compondo a linha de \(f\) duas vezes, a permutação completa é:
\[
\begin{aligned}
&A_1\leftrightarrow B_3,\quad A_2\leftrightarrow B_4,\quad
A_4\leftrightarrow B_2,\\
&C_1\leftrightarrow D_3,\quad C_2\leftrightarrow D_4,\quad
C_3\leftrightarrow D_1,\\
&A_5\leftrightarrow B_7,\quad A_6\leftrightarrow B_8,\quad
A_8\leftrightarrow B_6,\\
&C_5\leftrightarrow D_7,\quad C_7\leftrightarrow D_5,\quad
C_8\leftrightarrow D_6.
\end{aligned}
\]
São exatamente doze transposições disjuntas. A composição é uma involução sem tipo de arco fixo.

Verificação específica da longitude:
\[
\begin{aligned}
f(L)&=f(A_1)f(C_5)f(B_3)f(D_7)\\
&=C_2B_8D_4A_6,\\
f^2(L)&=B_3D_7A_1C_5.
\end{aligned}
\]
A sequência final é \(L\) após rotação cíclica de dois lugares.

## 4. Ação de h recalculada

A linha de \(h\) também se compõe em doze transposições:
\[
\begin{aligned}
&A_1\leftrightarrow A_5,\quad A_2\leftrightarrow A_6,\quad
A_4\leftrightarrow A_8,\\
&B_2\leftrightarrow B_6,\quad B_3\leftrightarrow B_7,\quad
B_4\leftrightarrow B_8,\\
&C_1\leftrightarrow D_5,\quad C_2\leftrightarrow D_6,\quad
C_3\leftrightarrow D_7,\\
&D_1\leftrightarrow C_5,\quad D_3\leftrightarrow C_7,\quad
D_4\leftrightarrow C_8.
\end{aligned}
\]
A composição direta confirma \(h^2=1\) em todos os rótulos da tabela. A relação \(hfh=f^{-1}\) pode ser verificada por composição das duas permutações.

## 5. O limite geométrico que permanece

A tabela atua nos tipos de arcos normais do toro cusp. Ela não nomeia diretamente os quatro pontos fixos de \(h\). Em particular, a ausência de arcos fixados por \(h\) não implica ausência de pontos fixos: pontos fixos podem estar nos vértices da triangulação do toro ou em interiores de células.

A Figura 6 fornece os oito vértices ideais e as simetrias
\[
f=(1234)(5876),\qquad h=(15)(26)(37)(48).
\]
Essas permutações são dados no nível dos vértices ideais dos tetraedros tridimensionais. Para transportá-las ao toro cusp, ainda precisamos da tabela completa de colagens de faces e da identificação das classes de arestas. Sem essas colagens, não é lícito deduzir a ação pontual nos vértices do link.

## 6. Estratégia combinatória para a próxima etapa

A reconstrução deve ser feita sem inferir a partir do desenho:
1. transcrever as quatro colagens de faces entre \(T,T'\) mostradas na Figura 6, com as correspondências ordenadas dos três vértices;
2. formar as classes de arestas da triangulação ideal e confirmar as duas classes globais mencionadas pelos autores;
3. construir o link do único vértice ideal: oito triângulos truncados, com vértices correspondentes às extremidades das arestas globais;
4. induzir \(h\) e \(f^2\) nesse complexo celular, usando as colagens efetivas;
5. localizar os pontos fixos de \(h\) e verificar a dupla transposição de \(f^2\) no conjunto marcado;
6. só depois comparar esses pontos com os quatro extremos do quociente por \(h\).

A checagem deve ser feita em duas formas independentes: composição combinatória das identificações e consistência com a ação afim do toro periférico da Etapa 133.

## 7. Resultado e classificação

- **Confirmado:** a Tabela 1 foi lida corretamente e a Etapa 134 calculou corretamente \(f^2\) nos 24 tipos de arco.
- **Confirmado:** \(f(L)=C_2B_8D_4A_6\) e \(f^2(L)=B_3D_7A_1C_5\), sendo a segunda palavra uma rotação cíclica de \(L\).
- **Confirmado:** \(f^2\) e \(h\) são produtos de doze transposições na ação sobre os tipos de arco.
- **Não determinado:** localização dos quatro pontos fixos de \(h\) no link cusp.
- **Não determinado:** correspondência desses pontos com os quatro extremos do tangle quociente.
- **Não determinado:** correspondência entre \(h\) de Kang–Rubinstein e a inversão forte específica de KWZ/kht++.
- **Correção de processo:** a ressalva oral feita durante a etapa foi equivocada; não altera o conteúdo matemático da Etapa 134.
- **Sem alegação de originalidade ou prioridade.**

## 8. Próximo passo

A Etapa 136 deve reconstruir as colagens das faces da Figura 6 e calcular as classes de arestas, para então construir explicitamente o link do vértice ideal e localizar os quatro pontos fixos. Se a figura publicada não fornecer informação suficiente para uma reconstrução inequívoca, a lacuna será registrada em vez de preenchida por uma rotulagem arbitrária.

## 9. Referências

- E. Kang e J. H. Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, *Geometry & Topology Monographs* 7 (2004), pp. 253–254, Figura 6, Figura 8 e Tabela 1. https://arxiv.org/pdf/math/0410541
- M. Snape, *Homological Invariants of Strongly Invertible Knots*, University of Glasgow, 2018. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf
- Diário de pesquisa, Etapas 131–134.
