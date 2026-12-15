# Etapa 161 — Auditoria do eixo, dos vértices e dos limites da Figura 2.5(a) para I₁(2;1) — 14/12/2026

## 1. Pergunta

A Etapa 160 determinou a estrutura topológica da curva \(\theta\), mas deixou em aberto onde os dois vértices \(A\cap K\) aparecem no diagrama de Sakuma. Nesta etapa, fazemos uma leitura direta da Figura 2.5(a), sem converter uma posição gráfica em uma identificação topológica não demonstrada.

## 2. O que a Figura 2.5(a) mostra efetivamente

A página impressa 184 de Sakuma apresenta:
- um eixo vertical indicado por uma seta na parte superior e por uma linha que continua abaixo do desenho;
- cinco caixas na parte superior, da esquerda para a direita:
  \[
  -c_n,\ -c_1,\ \alpha_1,\ -c_1,\ -c_n;
  \]
- uma caixa central inferior \(\alpha_n\);
- ramos contínuos e tracejados ligando essas regiões.

Para \(n=1\), a especialização é:
\[
-c_1,\ -c_1,\ \alpha_1,\ -c_1,\ -c_1,\ \alpha_1,
\]
com quatro caixas laterais \(-1\) e duas caixas centrais \(+2\) em \(I_1(2;1)\).

A linha do eixo passa pela região central superior \(\alpha_1\), continua entre as regiões centrais e reaparece abaixo de \(\alpha_n\). A imagem, portanto, mostra o eixo e a posição central das caixas, mas não desenha dois pontos marcados \(v_+,v_-\) nem fornece uma legenda dizendo que os centros das caixas são precisamente os pontos \(A\cap K\).

## 3. O que a definição de strong inversion permite afirmar

Por definição, \(\operatorname{Fix}(h)=A\) é um círculo que intersecta \(K\) em exatamente dois pontos. Logo:
\[
A\cap K=\{v_+,v_-\}.
\]

No quociente \(p:S^3\to S^3/h\), esses dois pontos tornam-se os dois vértices da curva \(\theta\). O círculo \(p(A)\), cortado nesses vértices, fornece dois arcos, e \(p(K)\) fornece a terceira aresta.

Isso determina a topologia abstrata do grafo, mas não a posição dos vértices em uma projeção particular.

## 4. Leitura geométrica prudente das caixas centrais

As caixas \(\alpha_1\) e \(\alpha_n\) estão alinhadas com o eixo vertical no desenho. Há duas interpretações que precisam ser distinguidas:

1. **Interpretação de posição:** as caixas centrais são regiões de torção localizadas no eixo do desenho.
2. **Interpretação de ponto fixo:** o centro de cada caixa coincide com um dos dois pontos \(A\cap K\).

A primeira é diretamente visível. A segunda não decorre apenas da imagem: uma caixa de torção representa um bloco de cruzamentos e não um ponto. Para provar a segunda, precisaríamos da convenção completa que descreve como o eixo atravessa os fios dentro das caixas e como o diagrama representa o par \((S^3,K)\), não apenas a posição esquemática do eixo.

Por isso, não rotulamos os centros de \(\alpha_1\) e \(\alpha_n\) como \(v_+\) e \(v_-\). São candidatos visuais naturais para orientar a investigação, não vértices identificados.

## 5. Os três arcos e a informação que falta

A construção abstrata é:
\[
A\setminus\{v_+,v_-\}=A_1\sqcup A_2,
\qquad
K\setminus\{v_+,v_-\}=K_+\sqcup K_-,
\]
com \(h(K_+)=K_-\). No quociente:
\[
B_1=p(A_1),\qquad B_2=p(A_2),\qquad e_K=p(K_+)=p(K_-).
\]

A Figura 2.5(a), por si só, não informa de modo marcado:
- qual ramo do desenho pertence a \(K_+\) e qual a \(K_-\);
- em que ponto cada ramo encontra o eixo;
- qual trecho do eixo corresponde a \(A_1\) e qual a \(A_2\), com orientação escolhida;
- como cada caixa é distribuída entre \(B_1,B_2,e_K\);
- os dados de sobre/por baixo depois de projetar a curva \(\theta\).

As linhas tracejadas e contínuas mostram a conectividade esquemática do diagrama, mas não substituem a especificação da ação involutiva em cada ramo nem uma projeção marcada do quociente.

## 6. Consequência para o algoritmo de Sakuma

O Passo 1 do algoritmo requer uma projeção de \(\theta(K,h)\) em que \(O=p(\operatorname{Fix}(h))\) seja uma reta e os dois vértices estejam no topo e na base. A Figura 2.5(a) não é essa projeção: ela é um diagrama do par antes da construção da projeção quociente.

Portanto, não é legítimo:
- tomar as caixas centrais como vértices sem uma convenção explícita;
- transportar diretamente os oito cruzamentos das caixas para a projeção de \(\theta\);
- inferir os cruzamentos entre as três arestas;
- atribuir índices ou sinais aos double points.

A auditoria confirma por que a Etapa 160 retirou a associação automática entre pares de caixas e arestas. Nenhum dado novo nesta figura autoriza restaurá-la.

## 7. Próximo passo metodológico

A próxima tentativa deve procurar uma apresentação equivalente de \(I_1(2;1)\) em que o eixo seja parte explícita do diagrama de tangle, com os dois pontos de interseção assinalados. Em paralelo, devemos examinar a descrição da equivalência na Proposição 3.6 de Sakuma e as figuras de 2-bridge que produzem os dois modelos, sem presumir que uma equivalência não marcada preserve a escolha de half-axis.

Se não encontrarmos tal apresentação, o resultado correto será registrar que a Figura 2.5(a) determina os parâmetros e a topologia geral, mas não contém dados suficientes para reconstruir univocamente a projeção de \(\theta\) exigida pelo algoritmo.

## 8. Estado dos resultados

- **Definição confirmada:** o eixo \(A\) intersecta \(K\) em exatamente dois pontos.
- **Topologia confirmada:** o quociente é um grafo \(\theta\) com dois vértices, duas arestas do eixo e uma aresta do nó.
- **Leitura direta da Figura 2.5(a):** eixo vertical, quatro caixas laterais \(-1\), duas caixas centrais \(+2\), ramos contínuos e tracejados.
- **Não demonstrado:** os centros das caixas \(\alpha_1,\alpha_n\) são os dois pontos fixos.
- **Não determinado:** localização marcada dos vértices e atribuição dos ramos às três arestas.
- **Não calculado:** projeção quociente completa, cruzamentos \(P\), índices, sinais e \(\eta\).

## 9. Referências

- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (1985), pp. 176–196, definição na p. 177; algoritmo da Seção 2, pp. 181–182; Figura 2.5, p. 184. https://math.cs.kitami.ac.jp/~kouno/paper/Sakuma1985.pdf
- M. Snape, *Homological Invariants of Strongly Invertible Knots*, PhD thesis, University of Glasgow, 2018, §2.1.1, pp. 23–24. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf
- Diário de pesquisa, Etapas 156–160.
