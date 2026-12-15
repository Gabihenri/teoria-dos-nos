# Etapa 159 — Órbitas dos blocos e esqueleto da curva θ para I₁(2;1) — 14/12/2026

## 1. Objetivo

Avançar da leitura literal da Figura 2.5(a) para a estrutura do quociente. A pergunta é quais dos seis blocos de torção do diagrama simétrico representam a mesma região no quociente pela involução forte.

A análise abaixo usa a simetria indicada no próprio diagrama de Sakuma. É uma reconstrução combinatória do esqueleto do quociente, não ainda uma reconstrução completa da projeção de \(\theta\) exigida pelo algoritmo de eta.

## 2. Seis blocos e ação da involução

Para \(n=1\), a Figura 2.5(a) tem seis blocos:
\[
B_1=-c_n,\quad B_2=-c_1,\quad
B_3=\alpha_1,\quad
B_4=-c_1,\quad B_5=-c_n,\quad
B_6=\alpha_n.
\]
Como \(n=1\), os rótulos são:
\[
(-c_1,-c_1,\alpha_1,-c_1,-c_1,\alpha_1).
\]
Na especialização \(I_1(2;1)\):
\[
(-1,-1,+2,-1,-1,+2).
\]

O diagrama é simétrico em relação à involução forte indicada pelo eixo. A ação permuta os blocos em pares:
\[
B_1\leftrightarrow B_5,\qquad
B_2\leftrightarrow B_4,\qquad
B_3\leftrightarrow B_6.
\]
Assim, há três órbitas de blocos:
\[
\mathcal O_c=\{B_1,B_5\},\quad
\mathcal O'_c=\{B_2,B_4\},\quad
\mathcal O_\alpha=\{B_3,B_6\}.
\]

A identificação de pares decorre da simetria do desenho: os dois blocos laterais externos correspondem entre si, os dois blocos laterais internos correspondem entre si, e os dois blocos centrais correspondem entre si. A afirmação é sobre as regiões de torção do diagrama, não sobre uma identificação ponto a ponto de cada cruzamento sem a convenção completa de projeção.

## 3. Esqueleto combinatório do quociente

O quociente da união do eixo fixo com o nó tem a estrutura de uma curva \(\theta\), com dois vértices e três arestas. As três órbitas de blocos fornecem a correspondência natural entre os três corredores de torção e as três arestas do quociente:

| Aresta do quociente | Órbita de blocos | Rótulo para \(I_1(2;1)\) |
|---|---|---:|
| \(e_c\) | \(\{B_1,B_5\}\) | \(-1\) |
| \(e'_c\) | \(\{B_2,B_4\}\) | \(-1\) |
| \(e_\alpha\) | \(\{B_3,B_6\}\) | \(+2\) |

A ordem das três arestas na curva \(\theta\) não está fixada por esta tabela. Ela depende da escolha de identificação dos vértices e da convenção de orientação do diagrama quociente. O que está determinado aqui é a partição dos seis blocos em três órbitas, com os rótulos herdados.

## 4. Contagem de cruzamentos: original e quociente

No diagrama simétrico original:
- cada bloco \(-1\) contém uma ocorrência de meia-volta;
- cada bloco \(+2\) contém duas ocorrências de meia-volta;
- os seis blocos somam oito ocorrências de cruzamento.

No quociente, cada par de blocos permutados representa uma única região de torção. A contagem por representantes das três órbitas é:
\[
1+1+2=4.
\]
Portanto, o esqueleto de torção da curva quociente tem quatro ocorrências de cruzamento nos três corredores, antes de qualquer escolha adicional de projeção e antes de se construir a região pseudo-fundamental.

Esta contagem de quatro é uma contagem de cruzamentos nos blocos representativos do quociente. Não deve ser identificada automaticamente com o número de double points \(P\) da região pseudo-fundamental de Sakuma: os double points dependem da projeção completa da curva \(\theta\), incluindo cruzamentos entre arestas e o modo como a projeção é organizada.

## 5. Limite da reconstrução: dados de sobre/por baixo

A simetria determina a correspondência dos blocos, mas a tabela de órbitas não determina sozinha:
- qual dos três corredores é o ramo superior/inferior em cada cruzamento;
- se os cruzamentos entre corredores aparecem na projeção escolhida;
- a orientação de cada aresta da curva \(\theta\);
- a posição dos dois vértices no topo e na base;
- a região pseudo-fundamental e os índices dos arcos.

Em particular, não atribuímos sinais \(\varepsilon_P\) nem diferenças de índices \(d_P\). A Etapa 156 mostrou que esses dados são indispensáveis para obter \(\widetilde\eta\).

## 6. Resultado e classificação

- **Reconstrução combinatória:** os seis blocos agrupam-se em três pares sob a involução indicada.
- **Quociente dos parâmetros:** os três corredores recebem rótulos \(-1,-1,+2\).
- **Contagem representativa:** quatro ocorrências de cruzamento nos blocos do quociente, contra oito no diagrama simétrico antes de identificar os pares.
- **Não demonstrado:** que esses quatro cruzamentos sejam exatamente os double points da região pseudo-fundamental.
- **Não calculado:** \(\widetilde\eta\) e \(\eta\) pelo algoritmo diagramático.

A conclusão principal é estrutural: a Figura 2.5 reduz os seis blocos a três órbitas de torção no quociente, compatíveis com as três arestas da curva \(\theta\). A passagem desta descrição combinatória para o diagrama projetado completo ainda requer a identificação geométrica dos vértices e a convenção de projeção.

## 7. Próxima etapa

A Etapa 160 deve fixar uma orientação para as três arestas e reconstruir a projeção planar da curva \(\theta\), preservando a ordem dos quatro cruzamentos representativos. Deve-se verificar se a projeção pode ser escolhida sem cruzamentos adicionais entre as arestas; se não, todos esses cruzamentos devem ser desenhados e classificados. Em seguida, posicionar o eixo como reta e construir a região pseudo-fundamental.

Não calcular eta até a lista completa \((d_P,\varepsilon_P)\) estar documentada.

## 8. Referências

- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (1985), Figura 2.5(a), p. 184, e algoritmo de seis passos, pp. 181–182. https://math.cs.kitami.ac.jp/~kouno/paper/Sakuma1985.pdf
- Diário de pesquisa, Etapas 156–158.
