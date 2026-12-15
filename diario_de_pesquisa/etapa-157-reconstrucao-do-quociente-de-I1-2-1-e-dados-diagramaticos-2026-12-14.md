# Etapa 157 — Reconstrução do quociente de I₁(2;1) e dados diagramáticos — 14/12/2026

## 1. Objetivo

Iniciar a aplicação direta do algoritmo de seis passos de Sakuma ao modelo \(I_1(2;1)\), sem recorrer à fórmula fechada da Proposição 2.3. A meta desta etapa é estabelecer com precisão o que a Figura 2.5(a) representa e qual transformação geométrica é necessária para obter a projeção de \(\theta(K,h)\).

## 2. Inspeção da Figura 2.5(a)

A imagem original da página 184 de Sakuma foi consultada diretamente (PDF, página impressa 184; página zero-indexada 8). O desenho contém:

- um eixo vertical indicado pela seta superior e pela linha que continua abaixo do bloco \(\alpha_n\);
- dois pontos onde o eixo encontra o diagrama do nó, que serão os vértices da curva \(\theta\);
- caixas de torção no ramo superior, com rótulos \(-c_n,-c_1,\alpha_1,-c_1,-c_n\);
- o bloco inferior \(\alpha_n\);
- conexões sólidas e tracejadas que descrevem o diagrama simétrico do par fortemente invertível.

A convenção da própria figura é inequívoca: uma caixa \(b\) representa \(b\) meias-voltas à direita. Portanto, no modelo \(I_1(2;1)\), as caixas laterais correspondentes a \(c_1=1\) são rotuladas \(-1\), enquanto o bloco central superior é rotulado \(\alpha_1=2\). A figura mostra ainda um bloco inferior \(\alpha_n\); para \(n=1\), é necessário interpretar a identificação/degeneração dos índices no diagrama, não duplicar automaticamente o parâmetro \(\alpha_1\) como se fossem dois parâmetros independentes.

## 3. Diagrama do par versus curva quociente

A definição de Sakuma é:
\[
\theta(K,h)=p(\operatorname{Fix}(h))\cup p(K),
\]
onde \(p:S^3\to S^3/h\cong S^3\) é o quociente. O eixo fixo projeta-se em uma aresta e o nó projeta-se em duas arestas que ligam os mesmos dois vértices. A união é, portanto, uma curva \(\theta\).

A Figura 2.5(a) deve ser lida como um diagrama do par \((K,h)\), com o eixo de inversão desenhado, e não como a região pseudo-fundamental do recobrimento cíclico. O procedimento conceitual correto é:

1. identificar a involução geométrica representada pelo eixo;
2. passar ao quociente, identificando os dois lados permutados pela involução;
3. conservar a imagem do eixo e a imagem do nó, obtendo as três arestas da curva \(\theta\);
4. escolher uma projeção admissível da curva quociente em que a imagem do eixo seja uma reta e os vértices estejam no topo e na base;
5. somente então construir a região pseudo-fundamental e aplicar a indexação de Sakuma.

Não se pode simplesmente contar as interseções visíveis na Figura 2.5(a) como os double points \(P\) do passo 4. O conjunto \(P\) é o dos cruzamentos da projeção da curva \(\theta\) na região pseudo-fundamental. A passagem ao quociente e a escolha da projeção precedem essa contagem.

## 4. O que já está determinado para I₁(2;1)

Da Proposição 3.6, para \(4_1=K(5,2)\) e \(5/2=[2,2]\), um dos dois modelos é:
\[
I_1(2;1).
\]

Da Figura 2.5(a), com \(n=1\):
- parâmetro central \(\alpha_1=2\);
- parâmetro lateral \(c_1=1\), desenhado em caixas \(-c_1=-1\);
- convenção de torção: meia-volta à direita por unidade positiva do rótulo da caixa.

Da definição de \(\theta\):
- existem dois vértices, correspondentes a \(K\cap\operatorname{Fix}(h)\);
- há três arestas entre esses vértices: a imagem do eixo e as duas imagens dos semiarcos do nó;
- a projeção pretendida deve colocar o eixo como reta vertical e os vértices nos extremos superior e inferior.

Esses dados identificam a estrutura e os parâmetros, mas ainda não fornecem uma lista verificada de cruzamentos da projeção quociente.

## 5. Por que ainda não calculamos \(\eta\) nesta etapa

Para cada cruzamento \(P\) da região pseudo-fundamental, o algoritmo exige:
\[
d_P=\operatorname{index}(\text{ramo superior})
-\operatorname{index}(\text{ramo inferior})
\]
e o sinal \(\varepsilon_P\), determinado pelo sentido em que o ramo inferior atravessa o superior.

Logo, uma tabela de cálculo válida precisa conter, para cada cruzamento:
\[
(P,\ \text{ramo superior},\ \text{ramo inferior},\
\operatorname{index}(\alpha),\
\operatorname{index}(\beta),\
d_P,\ \varepsilon_P).
\]

A inspeção da Figura 2.5(a), sem uma reconstrução explícita do mapa de quociente e da projeção correspondente, não basta para preencher essa tabela sem ambiguidades. Em particular, não temos ainda um diagrama de \(\theta(I_1(2;1))\) com todos os cruzamentos e dados de sobre/por baixo certificados.

Por isso, não apresentamos nesta etapa um \(\widetilde\eta\) ou um novo eta-polinômio. Qualquer lista de \(x_i\) sem a tabela de cruzamentos seria uma inferência não auditável e repetiria precisamente o problema que esta investigação pretende evitar.

## 6. Próxima operação geométrica

A continuação deve produzir uma figura intermediária marcada, antes de calcular qualquer polinômio:

- destacar o eixo e os dois vértices;
- separar as duas metades do diagrama do nó permutadas pela involução;
- indicar a identificação dessas metades no quociente;
- traçar as três arestas da \(\theta\)-curva;
- registrar os cruzamentos e seus dados de sobre/por baixo;
- construir a faixa pseudo-fundamental, com as identificações de fronteira.

Se a figura publicada não determinar uma projeção quociente única, devemos explicitar a escolha de projeção e demonstrar que as mudanças admissíveis não alteram o invariante. Até essa construção, o cálculo direto de \(I_1(2;1)\) permanece aberto.

## 7. Estado e conclusões

- **Confirmado:** a Figura 2.5(a) representa o diagrama simétrico do par fortemente invertível com eixo indicado.
- **Confirmado:** para \(I_1(2;1)\), os parâmetros são \(\alpha_1=2\) e \(c_1=1\), com as caixas laterais desenhadas como \(-1\).
- **Confirmado conceitualmente:** o quociente do eixo unido ao nó é uma curva \(\theta\) com dois vértices e três arestas.
- **Não realizado:** reconstrução explícita e marcada da projeção quociente e da região pseudo-fundamental.
- **Não calculado:** \(\widetilde\eta\) e \(\eta\) pelo algoritmo de seis passos para \(I_1(2;1)\).
- **Em aberto:** divergência entre a Proposição 2.3 e o apêndice; correspondência entre \(H,G\) e os modelos individuais; identificação do puncture especial \(*\).

## 8. Referências

- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (1985), pp. 176–196, em particular Seção 2, Figuras 2.2–2.5, e Proposição 3.6. https://math.cs.kitami-it.ac.jp/~kouno/paper/Sakuma1985.pdf
- Diário de pesquisa, Etapas 151–156.
