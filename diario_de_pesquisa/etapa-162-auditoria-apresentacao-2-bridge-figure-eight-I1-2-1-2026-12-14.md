# Etapa 162 — Auditoria da apresentação 2-bridge do figure-eight e dos modelos I₁ — 14/12/2026

## 1. Objetivo

Investigar se a apresentação 2-bridge \(S(5,2)\) e os diagramas de inversões fortes reproduzidos por Snape fornecem os dados que faltavam para marcar os dois vértices e reconstruir a projeção quociente \(\theta\) de \(I_1(2;1)\).

## 2. Identificação 2-bridge confirmada

Snape, §1.2.2, pp. 20–22, descreve o método de Sakuma para construir diagramas que exibem a inversão forte de nós 2-bridge. Para o figure-eight:
\[
K=4_1=S(5,2),\qquad \frac52=[2,2].
\]
Como \(2^2=4\not\equiv1\pmod5\), aplica-se o primeiro caso da classificação de Sakuma. Os dois modelos são:
\[
I_1(2;1),\qquad I_1(-2;-1).
\]
A afirmação aparece no Exemplo 1.2.12 de Snape e corresponde à Proposição 3.6(1) de Sakuma.

Isso confirma que \(I_1(2;1)\) é um dos dois pares fortemente invertíveis associados ao figure-eight, e não apenas uma notação diagramática informal.

## 3. O que a apresentação de Snape acrescenta

Snape reproduz:
- a Figura 1.9, com duas vistas das duas inversões fortes do figure-eight, identificadas como \((4_1,h_1)\) e \((4_1,h_2)\);
- a Figura 1.10, modelo geral do diagrama fortemente invertível \(I_1(\alpha_1,\ldots,\alpha_m;c_1,\ldots,c_m)\);
- a Proposição 1.2.11, que associa os dois modelos I₁ à expansão contínua do nó 2-bridge.

Para \(m=1\), os parâmetros de \(I_1(2;1)\) são \(\alpha_1=2\) e \(c_1=1\). A estrutura esquemática tem quatro posições laterais associadas a \(-c_1\) e duas posições centrais associadas a \(\alpha_1\), como já registrado na leitura da Figura 2.5 de Sakuma.

A fonte independente confirma a procedência do diagrama e a correspondência dos parâmetros. Não acrescenta, porém, uma convenção de marcação dos pontos \(A\cap K\) nem uma tabela que diga como os ramos se identificam sob o quociente.

## 4. Duas inversões e a ambiguidade que permanece

Sakuma e Snape distinguem duas classes de inversões fortes para \(4_1\). A classificação identifica os modelos \(I_1(2;1)\) e \(I_1(-2;-1)\), mas não fornece, nas figuras consultadas, uma identificação marcada entre:
- a involução \(H\) reconstruída na triangulação \(m004\);
- a involução \(G=F^2H\);
- os rótulos \(h_1,h_2\) usados por Snape;
- os dois modelos \(I_1(2;1)\) e \(I_1(-2;-1)\).

A correspondência de conjuntos já estabelecida entre \(\{H,G\}\) e as duas classes de inversão forte continua válida como resultado estrutural. A atribuição individual continua em aberto. Não se deve inferi-la apenas da semelhança visual entre desenhos, nem da igualdade ou oposição de um polinômio enquanto a discrepância editorial da fórmula de \(\eta\) permanecer sem solução.

## 5. A apresentação 2-bridge não resolve a marcação dos vértices

O método 2-bridge fornece uma apresentação do par \((K,h)\) que exibe a inversão, mas as figuras esquemáticas examinadas não marcam explicitamente os dois pontos \(A\cap K\) como vértices nomeados nem fornecem uma projeção do grafo quociente \(\theta\) com:
- as duas componentes de \(A\setminus(A\cap K)\) destacadas;
- um dos semiarcos de \(K\setminus(A\cap K)\) escolhido como representante;
- as identificações do outro semiarco pela involução;
- os cruzamentos projetados e seus dados de sobre/por baixo.

A Figura 1.10 é uma apresentação diagramática do par fortemente invertível. Não é a projeção \(\theta\) do Passo 1 do algoritmo de Sakuma. A Figura 2.2 de Snape ilustra a construção quociente para o trefoil, não para \(I_1(2;1)\). Não podemos transportar os detalhes locais desse exemplo para o figure-eight sem uma equivalência marcada.

## 6. Consequência metodológica

O avanço desta etapa é uma identificação rigorosa da origem 2-bridge:
\[
4_1=S(5,2),\quad 5/2=[2,2],\quad
\{(4_1,h_1),(4_1,h_2)\}
\leftrightarrow
\{I_1(2;1),I_1(-2;-1)\}.
\]

Não foi obtida uma projeção quociente marcada. Portanto:
- não identificamos os vértices com centros das caixas centrais;
- não distribuímos as seis caixas entre as três arestas;
- não contamos os double points da região pseudo-fundamental;
- não atribuímos índices \(d_P\) nem sinais \(\varepsilon_P\);
- não calculamos \(\widetilde\eta\) nem \(\eta\) pelo algoritmo diagramático.

## 7. Próxima direção de trabalho

A investigação deve agora explorar a construção quociente a partir do diagrama 2-bridge com a involução explicitada, em vez de tentar extrair mais informação de uma figura esquemática. A alternativa concreta é reconstruir a ação de meia-volta no modelo de Schubert \(S(5,2)\), localizar os dois pontos fixos do eixo na apresentação, e então efetuar o quociente por setores. Cada identificação deve ser acompanhada por uma isotopia ou mapa marcado; se o modelo de Schubert não preservar a involução escolhida, ele não serve para esta finalidade.

## 8. Estado dos resultados

- **Confirmado:** \(4_1=S(5,2)\), \(5/2=[2,2]\).
- **Confirmado:** \(2^2\not\equiv1\pmod5\), portanto há duas classes de inversões fortes.
- **Confirmado:** os modelos de Sakuma são \(I_1(2;1)\) e \(I_1(-2;-1)\).
- **Confirmado:** Snape reproduz os diagramas esquemáticos de ambas as inversões e o template I₁.
- **Não determinado:** qual dos modelos corresponde a \(H\) ou \(G\).
- **Não determinado:** localização marcada dos dois vértices no diagrama I₁.
- **Não produzido:** projeção quociente \(\theta\) completa para \(I_1(2;1)\).
- **Não calculado:** dados de cruzamentos e eta-polinômio diagramático.

## 9. Referências

- M. Snape, *Homological Invariants of Strongly Invertible Knots*, PhD thesis, University of Glasgow, 2018, §1.2.2, pp. 20–22, Figuras 1.9–1.10, Proposição 1.2.11 e Exemplo 1.2.12. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf
- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (1985), pp. 176–196, Proposição 3.6 e Figura 2.5. https://math.cs.kitami.ac.jp/~kouno/paper/Sakuma1985.pdf
- M. Snape, §2.1.1, Figura 2.2: exemplo da construção quociente para o trefoil, não para o figure-eight.
- Diário de pesquisa, Etapas 156–161.
