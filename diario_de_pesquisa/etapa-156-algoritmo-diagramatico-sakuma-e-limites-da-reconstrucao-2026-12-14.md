# Etapa 156 — Algoritmo diagramático de Sakuma e limites da reconstrução — 14/12/2026

## 1. Objetivo

Retomar a investigação após a Etapa 155, agora com leitura direta da Seção 2 de Sakuma (1985), em especial o algoritmo de seis passos, Figuras 2.2–2.5 e a aplicação ao Exemplo 2.2. Determinar exatamente quais dados são necessários para recalcular os eta-polinômios dos modelos \(I_1\) de \(4_1\), \(5_2\) e \(6_1\), e corrigir as ambiguidades bibliográficas de \(p/q\) e \(q/p\).

## 2. Algoritmo de seis passos: transcrição auditada

Sakuma, Seção 2, pp. 181–183, define o procedimento:

1. Desenhar a projeção de \(\theta(K,h)\), de modo que \(O=p(\operatorname{Fix}(h))\) seja uma reta e os dois vértices da \(\theta\)-curva estejam no topo e na base.
2. Construir a região pseudo-fundamental do recobrimento cíclico infinito de \(E(O)\).
3. Indexar e orientar os arcos: o arco superior recebe índice zero e orientação para baixo. A partir do extremo de um arco já orientado, toma-se o ponto oposto e orienta-se o arco seguinte para que esse ponto seja seu início; seu índice aumenta ou diminui uma unidade conforme o ponto oposto esteja à direita ou à esquerda.
4. Para cada cruzamento \(P\), identificar o ramo superior \(\alpha\) e o inferior \(\beta\), definir \(d_P=\operatorname{index}(\alpha)-\operatorname{index}(\beta)\), e atribuir sinal positivo ou negativo conforme o ramo inferior atravesse o superior da esquerda para a direita ou da direita para a esquerda.
5. Formar \(\widetilde\eta=\sum_P\varepsilon_P x_{d_P}\).
6. Substituir \(x_i=t^{i-1}-2t^i+t^{i+1}\), obter \(\eta'\) e converter seus coeficientes \(b_i\) para os coeficientes \(a_i\) de \(\eta\):
\[
a_0=-2\sum_{j\geq1}b_{2j},\qquad
a_1=-\sum_{j\geq1}b_{2j+1},\qquad
a_i=b_i\ (i\geq2).
\]

A definição topológica que antecede o algoritmo continua sendo a construção do enlace \(O\cup L\), com \(O=p(\operatorname{Fix}(h))\), \(L=p(l)\) e \(l\) uma longitude preferida escolhida disjunta de sua imagem por \(h\). O polinômio é calculado por números de linking entre uma elevação de \(L\) e suas translações no recobrimento cíclico.

## 3. Controle interno: reprodução do Exemplo 2.2 de Sakuma

Sakuma fornece explicitamente, para o exemplo ilustrado na Figura 2.2:
\[
\widetilde\eta=x_{-3}+x_{-1}+x_0+x_1+x_3.
\]
Após a substituição \(x_i=t^{i-1}-2t^i+t^{i+1}\), a fonte registra:
\[
\eta'(t)=[0,-1,2,-2,1].
\]
A conversão do passo 6 dá:
\[
a_0=-2(2+1)=-6,\qquad
a_1=-(-2)=2,
\]
e \(a_2=2,a_3=-2,a_4=1\). Portanto:
\[
\eta(t)=[-6,2,2,-2,1],
\]
que coincide com o valor do Exemplo 2.1.

Este controle confirma a transcrição e a interpretação do passo final. Não é, contudo, um cálculo independente dos modelos \(I_1\) em estudo: Sakuma já fornece os cruzamentos da Figura 2.2.

## 4. O que a Figura 2.5 fornece — e o que não fornece

A Figura 2.5(a) apresenta o modelo \(I_1(\alpha_1,\ldots,\alpha_n;c_1,\ldots,c_n)\), com caixas \(-c_i\) e \(\alpha_i\), além da convenção segundo a qual uma caixa \(b\) representa \(b\) meias-voltas à direita.

A figura fornece um diagrama simétrico do modelo fortemente invertível. Porém, ela não apresenta:
- a projeção da curva quociente \(\theta(K,h)\) no formato exigido pelo passo 1;
- a região pseudo-fundamental do recobrimento;
- a indexação dos arcos dessa região;
- os sinais e diferenças de índices de cada cruzamento.

Não é válido identificar automaticamente os cruzamentos visíveis nas caixas de torção com os cruzamentos \(P\) do passo 4. O algoritmo conta cruzamentos na projeção específica da \(\theta\)-curva e na região pseudo-fundamental, com sobre/por baixo e orientação determinados. Uma mudança de projeção ou de convenção de eixo pode alterar a lista intermediária, embora o invariante final permaneça.

Para realizar um cálculo diagramático independente de \(I_1(2;1)\), \(I_1(-2;-1)\) e \(I_1(4;-1)\), ainda precisamos construir, para cada modelo, a projeção quociente marcada e documentar cada arco e cruzamento. A triangulação do cusp de \(m004\), os pontos fixos \(Q_0,Q_2,m_4,m_{11}\) e o emparelhamento dos extremos não contêm essa informação de projeção.

## 5. Correção bibliográfica: \(p/q\) versus \(q/p\)

A leitura integral do artigo de Sakuma mostra que a questão aparece em mais de um lugar:

- Antes da Proposição 3.6, Sakuma define explicitamente a expansão contínua de \(p/q\).
- A legenda da Figura 3.2 escreve \(q/p=[2,4,6,2]\) no exemplo ilustrativo.
- A nota introdutória da tabela do apêndice também diz que a terceira coluna representa a expansão de \(q/p\).
- Entretanto, para o tipo \((p,q)=(5,2)\), a linha de \(4_1\) registra \([2,2]\), e \([2,2]=2+1/2=5/2=p/q\), não \(2/5=q/p\).

Assim, não se trata apenas de uma frase isolada no apêndice: a legenda da Figura 3.2 repete a notação \(q/p\), enquanto a convenção textual da Proposição 3.6 e os exemplos da tabela apontam para \(p/q\).

A leitura mais consistente é que as duas ocorrências \(q/p\) na Figura 3.2 e no apêndice são erros tipográficos, devendo ser \(p/q\). Isso é uma conclusão editorial interna fortemente apoiada pelo exemplo \(4_1\), mas não localizamos errata formal do autor. A Etapa 153 deve ser lida com esta precisão adicional.

Para o exemplo da Figura 3.2, a fração contínua indicada é:
\[
[2,4,6,2]=2+\frac{1}{4+\frac{1}{6+\frac12}}=\frac{121}{54}.
\]
Portanto, também nesse exemplo o valor da expansão escrita corresponde a \(p/q=121/54\), não a \(q/p=54/121\).

## 6. Relação com a divergência algébrica

A correção \(q/p\to p/q\) resolve a inconsistência da nota de convenção, mas não altera os modelos da Proposição 3.6 para os tipos \((5,2)\), \((7,2)\) e \((9,2)\), pois estes já foram obtidos da expansão \(p/q\):
\[
5/2=[2,2],\quad 7/2=[4,-2],\quad 9/2=[4,2].
\]

Consequentemente, a discrepância entre a substituição literal da Proposição 2.3 e os coeficientes da tabela permanece:
- \(4_1\): os dois modelos diferem no sinal do coeficiente \(t^3\);
- \(5_2\): o primeiro modelo difere nos coeficientes \(t^4,t^5\);
- \(6_1\): os dois modelos testados coincidem nos coeficientes de grau pelo menos três.

O algoritmo de seis passos oferece uma rota de verificação independente, mas ainda não foi aplicado aos três modelos porque a projeção quociente marcada não foi reconstruída. Não podemos declarar que o algoritmo confirma a fórmula ou a tabela nesses casos.

## 7. Consequências para a identificação das inversões

A Figura 3.2 identifica, no caso \(q^2\not\equiv1\pmod p\), \(h\) e \(fh\) como as duas inversões fortes não equivalentes. Para o figure-eight, ambas são relevantes.

Entretanto, a figura é um esquema de ação e não contém uma identificação marcada com os vértices e pontos médios do cusp SnapPy. A identificação abstrata dos grupos não determina qual eixo geométrico corresponde a \(H\) ou \(G=F^2H\). O eta-polynomial também não pode ser usado para rotular os eixos enquanto a discrepância da fórmula/tabela não for resolvida.

## 8. Estado dos resultados

- **Confirmado na fonte primária:** algoritmo de seis passos, incluindo orientação, indexação, sinal e diferença de índices dos cruzamentos.
- **Controle reproduzido:** Exemplo 2.2 de Sakuma e conversão do polinômio \(\widetilde\eta\) para \(\eta\).
- **Confirmado:** a Figura 2.5 especifica caixas \(-c_i\) e a convenção de meias-voltas à direita.
- **Correção editorial fortemente indicada:** as ocorrências \(q/p\) na Figura 3.2 e no apêndice devem ser \(p/q\), em conformidade com a Proposição 3.6 e com a linha \(4_1\).
- **Não realizado:** cálculo independente de \(\eta\) para os modelos \(I_1\) de \(4_1,5_2,6_1\) pelo algoritmo de seis passos.
- **Em aberto:** divergência entre a Proposição 2.3 e o apêndice.
- **Em aberto:** correspondência marcada entre \(H,G\) e os eixos \(h,fh\).
- **Em aberto:** puncture especial \(*\).

## 9. Próxima etapa

A Etapa 157 deve tentar construir explicitamente a projeção \(\theta(K,h)\) para os dois modelos de \(4_1\) a partir da Figura 2.5 e da construção do quociente \(S^3/h\). O trabalho deve começar por um único modelo, \(I_1(2;1)\), e registrar graficamente:
1. eixo fixo e dois vértices;
2. projeção da curva quociente;
3. região pseudo-fundamental;
4. índices e orientações dos arcos;
5. lista de cruzamentos com \((d_P,\varepsilon_P)\);
6. polinômio final.

Só depois de uma reconstrução completa e auditável devemos repetir para \(I_1(-2;-1)\). Se a Figura 2.5 não determinar sozinha uma projeção sem escolhas adicionais, essas escolhas devem ser explicitadas e relacionadas por isotopias, sem inventar cruzamentos.

A dissertação de Framba (2022) continua indisponível para leitura direta nesta sessão; o registro institucional confirma apenas que contém uma prova da fórmula e uma tabela até nove cruzamentos. Não se atribui à dissertação qualquer correção específica.

## 10. Referências

- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (1985), pp. 176–196, Seção 2, Figuras 2.2–2.5, Proposição 2.3, Seção 3, Proposição 3.6, Figura 3.2 e apêndice. https://math.cs.kitami.ac.jp/~kouno/paper/Sakuma1985.pdf
- G. Framba, *Equivariant concordance and 2-bridge knots*, Università di Pisa, 2022. Registro institucional: https://etd.adm.unipi.it/theses/available/etd-10122022-153438/
- Diário de pesquisa, Etapas 150–155.
