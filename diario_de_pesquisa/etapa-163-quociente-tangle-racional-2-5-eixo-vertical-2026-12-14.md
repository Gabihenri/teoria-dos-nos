# Etapa 163 — Quociente do tangle racional de fração 2/5 pela meia-volta vertical — 14/12/2026

## 1. Objetivo

Dar um passo além da identificação 2-bridge da Etapa 162. Procuramos uma construção explícita do quociente que localize os dois pontos fixos do eixo no tangle racional de fração \(2/5\), associado ao figure-eight \(S(5,2)\).

## 2. Fonte e convenções

Kanji Morimoto, Makoto Sakuma e Yoshiyuki Yokota, “Identifying tunnel number one knots”, *Journal of the Mathematical Society of Japan* 48 (1996), 667–688, §2, Lemma 2.4, Figuras 2.4–2.5.

A fonte usa um tangle racional \((B,t)\) de inclinação \(\beta/\alpha\). Denota por \(f\) a rotação de \(\pi\) em torno do eixo horizontal e por \(g\) a rotação de \(\pi\) em torno do eixo vertical.

Quando \(\beta\) é par, \(g\) preserva as duas componentes de \(t\), e \(t\cap\operatorname{Fix}(g)\) consiste em dois pontos \(v_1,v_2\). Se \(v_1v_2\) é o subarco do eixo entre eles e
\[
s=\operatorname{cl}(\operatorname{Fix}(g)-v_1v_2),
\]
então o quociente
\[
(B,t\cup s)/g
\]
é naturalmente um tangle racional de inclinação \((\beta/2)/\alpha\). A imagem do eixo fixo é paralela a um arco de inclinação \(0\).

## 3. Especialização para o tangle de fração 2/5

Para o modelo racional associado a \(S(5,2)\), tomamos:
\[
\alpha=5,\qquad \beta=2,\qquad \frac{\beta}{\alpha}=\frac25.
\]
Como \(\beta=2\) é par, a segunda parte do Lema 2.4 aplica-se à rotação vertical \(g\).

Consequências:
1. \(g\) preserva cada uma das duas componentes do tangle \(t\);
2. o eixo vertical intersecta \(t\) em exatamente dois pontos \(v_1,v_2\);
3. o subarco \(v_1v_2\) do eixo é o trecho interno entre os pontos fixos;
4. após acrescentar o arco complementar \(s\) do eixo e tomar o quociente, obtemos:
\[
\boxed{\frac{\beta/2}{\alpha}=\frac15.}
\]
5. a imagem do eixo fixo é paralela a um arco de inclinação \(0\) no tangle quociente.

Este é um resultado explícito de tangle quociente, e não apenas uma contagem ou uma inferência visual.

## 4. Relação com o modelo I₁(2;1)

Di Prisa e Framba, *Algebraic & Geometric Topology* 25 (2025), §2.3, afirmam que a involução forte no diagrama
\[
I_1(\alpha_1,\ldots,\alpha_n;c_1,\ldots,c_n)
\]
é a rotação de \(\pi\) em torno do eixo vertical (Figura 1). Para \(4_1=S(5,2)\), a Proposição 3.6 de Sakuma fornece os modelos \(I_1(2;1)\) e \(I_1(-2;-1)\), conforme também a discussão de Snape.

Assim, há uma compatibilidade estrutural importante: tanto a construção de I₁ quanto a construção racional de Morimoto–Sakuma–Yokota usam uma meia-volta em torno de um eixo vertical.

Entretanto, ainda não foi exibido um homeomorfismo marcado entre:
- a bola e o tangle racional \((B,t)\) de fração \(2/5\) de Morimoto–Sakuma–Yokota;
- o diagrama fechado \(I_1(2;1)\) de Sakuma;
- o par triangulado \((m004,H)\) reconstruído nas etapas 139–151.

Portanto, a fração \(1/5\) é o quociente comprovado para a rotação vertical do tangle racional \(2/5\). A identificação desse quociente com a porção correspondente da curva \(\theta(4_1,I_1(2;1))\) permanece condicionada à equivalência marcada dos modelos.

## 5. Localização dos vértices e limite do resultado

O Lema 2.4 identifica os pontos:
\[
v_1,v_2=t\cap\operatorname{Fix}(g)
\]
como os dois pontos fixos no interior do tangle racional. Eles são candidatos naturais aos vértices da curva \(\theta\) quando a involução se estende ao fechamento que produz o nó.

A extensão ao fechamento e a identificação marcada com \(I_1(2;1)\) ainda precisam ser verificadas. Não atribuímos coordenadas ou posições às caixas \(\alpha_1,\alpha_n\) da Figura 2.5 de Sakuma. Em particular, o lema não diz que os pontos \(v_1,v_2\) são os centros das caixas centrais.

O resultado também não fornece a projeção completa da curva \(\theta\), os cruzamentos entre suas três arestas, nem os dados de sobre/por baixo exigidos para a região pseudo-fundamental de Sakuma.

## 6. Direção e puncture especial: distinção necessária

Di Prisa–Framba especificam que, no diagrama I₁, a direção considerada é a meia-eixo não limitada orientada indicada nas figuras, salvo indicação em contrário. Isso fixa uma convenção de direção para o objeto dirigido usado naquele artigo.

Essa informação não identifica automaticamente o puncture especial \(*\) da esfera \(S^2_{4,*}\) de KWZ. Direção é uma escolha de half-axis orientado; puncture é um extremo marcado do tangle quociente. A passagem entre eles exige o mapa de fronteira marcado que ainda não construímos.

## 7. Estado dos resultados

- **Teorema aplicado:** para o tangle racional de fração \(2/5\), a meia-volta vertical preserva os dois fios e tem dois pontos fixos no tangle.
- **Quociente calculado:** acrescentando o arco complementar do eixo, o tangle quociente tem fração \(1/5\).
- **Eixo no quociente:** sua imagem é paralela a um arco de inclinação \(0\).
- **Compatibilidade estrutural:** o diagrama I₁ de Sakuma também usa meia-volta em torno do eixo vertical.
- **Não demonstrado:** a equivalência marcada entre o tangle racional \(2/5\), o fechamento I₁(2;1) e a involução \(H\) da triangulação.
- **Não determinado:** correspondência dos pontos \(v_1,v_2\) com os extremos do tangle KWZ ou com \(Q_0,Q_2,m_4,m_{11}\).
- **Não calculado:** projeção completa \(\theta\), double points, índices, sinais e \(\eta\).

## 8. Próxima etapa

A Etapa 164 deve construir explicitamente a extensão da rotação vertical do tangle \(2/5\) sobre o fechamento racional que produz \(S(5,2)\), incluindo o mapa na esfera de quatro furos da fronteira. O objetivo é determinar se os pontos \(v_1,v_2\) e o arco fixo do quociente correspondem ao modelo \(I_1(2;1)\) ou ao outro representante, sem confundir equivalência não marcada com equivalência de pares fortemente invertíveis.

## 9. Referências

- K. Morimoto, M. Sakuma e Y. Yokota, “Identifying tunnel number one knots”, *J. Math. Soc. Japan* 48 (1996), 667–688, §2, Lema 2.4, Figuras 2.4–2.5. https://projecteuclid.org/journals/journal-of-the-mathematical-society-of-japan/volume-48/issue-4/Identifying-tunnel-number-one-knots/10.2969/jmsj/04840667.pdf
- A. Di Prisa e G. Framba, “A new invariant of equivariant concordance and results on 2-bridge knots”, *Algebraic & Geometric Topology* 25 (2025), 1117–1132, §2.3, Figura 1. https://msp.org/agt/2025/25-2/agt-v25-n2-p12-s.pdf
- M. Sakuma, “On Strongly Invertible Knots” (1985), Proposição 3.6, Figura 2.5. https://math.cs.kitami.ac.jp/~kouno/paper/Sakuma1985.pdf
- Diário de pesquisa, Etapas 156–162.
