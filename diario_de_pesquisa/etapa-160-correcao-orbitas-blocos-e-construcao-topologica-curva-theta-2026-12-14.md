# Etapa 160 — Correção das órbitas de blocos e construção topológica da curva θ — 14/12/2026

## 1. Objetivo

Auditar a passagem feita na Etapa 159 entre os seis blocos da Figura 2.5(a) de Sakuma e as três arestas da curva \(\theta\). A consulta à exposição independente de Snape (2018), que explica a construção de Sakuma, mostra que a identificação proposta na Etapa 159 não estava justificada e deve ser retirada.

## 2. Construção topológica correta do grafo θ

Seja \((K,h)\) um nó fortemente invertível, com eixo \(A=\operatorname{Fix}(h)\), e seja
\[
p:S^3\longrightarrow S^3/h\cong S^3
\]
a projeção quociente.

O eixo \(A\) é fixado ponto a ponto pela involução, de modo que sua imagem \(B=p(A)\) continua sendo um círculo. Como \(A\cap K\) consiste em dois pontos, \(B\) encontra \(p(K)\) em dois pontos, que são os vértices do grafo. A involução reverte a orientação de \(K\); por isso, o quociente \(p(K)\) é um arco que liga esses dois vértices.

O círculo \(B\), cortado pelos dois vértices, fornece dois arcos distintos. Juntando esses dois arcos com o arco \(p(K)\), obtemos exatamente três arestas entre os mesmos dois vértices:
\[
\boxed{\theta=B_1\cup B_2\cup e_K.}
\]

Esta é a origem topológica do grafo \(\theta\):
- \(B_1\): primeiro arco do eixo entre os pontos fixos;
- \(B_2\): segundo arco do eixo entre os pontos fixos;
- \(e_K=p(K)\): arco quociente do nó.

Snape descreve explicitamente \(B=p(\operatorname{Fix}(h))\), \(L=p(l\cup h(l))\), e observa que \(p(K)\) é uma aresta do grafo \(\theta\) (Snape 2018, §2.1.1, pp. 23–24; linhas 1911–1941 da versão PDF consultada). O desenho da construção está na Figura 2.2 da tese.

## 3. Correção expressa da Etapa 159

A Etapa 159 agrupou os seis blocos de torção em três pares:
\[
\{B_1,B_5\},\quad \{B_2,B_4\},\quad \{B_3,B_6\},
\]
e associou esses pares, respectivamente, às três arestas do grafo \(\theta\).

Essa associação não decorre da construção quociente descrita acima. As três arestas já são determinadas topologicamente como os dois subarcos do eixo e o arco \(p(K)\). Não há justificativa para identificar cada uma delas com um par de caixas de torção.

Além disso, a simetria visual de um diagrama não basta para determinar uma ação ponto a ponto ou uma permutação de caixas. Seria necessário especificar a involução no diagrama projetado, sua ação nos ramos e os dados de sobre/por baixo. A Figura 2.5(a), na leitura realizada até agora, não foi acompanhada de tal tabela de ação.

Portanto, ficam **retiradas como conclusões**:
1. a afirmação de que os seis blocos se agrupam necessariamente nos três pares listados;
2. a correspondência entre esses três pares e as três arestas do grafo \(\theta\);
3. a conclusão de que o quociente possui quatro cruzamentos representativos obtidos por \(1+1+2\).

A contagem de oito ocorrências de cruzamento nos blocos do diagrama original, lida literalmente a partir dos seis blocos especializados, continua sendo uma contagem local das caixas do desenho. Ela não determina a contagem no diagrama quociente nem na região pseudo-fundamental.

## 4. O que permanece válido

Para \(I_1(2;1)\), a leitura da Figura 2.5(a) em \(n=1\) continua indicando seis posições de caixas:
- quatro caixas laterais rotuladas \(-c_1=-1\);
- duas caixas centrais rotuladas \(\alpha_1=2\).

A legenda de Sakuma informa que uma caixa rotulada \(b\) representa \(b\) meias-voltas à direita. Assim, há oito ocorrências de cruzamento dentro dos blocos de torção do diagrama representado.

A estrutura topológica do quociente também permanece válida: dois vértices e três arestas, sendo duas provenientes do eixo e uma proveniente do nó. O que não está determinado é como as seis caixas se distribuem ao longo dessas três arestas após a projeção quociente, nem como os cruzamentos se apresentam na projeção usada para calcular \(\eta\).

## 5. Próxima reconstrução necessária

A Etapa 161 deve abandonar a associação caixa-par/aresta e construir os três arcos diretamente:

1. localizar os dois pontos \(A\cap K\), que se tornam os vértices;
2. identificar os dois componentes de \(A\setminus(A\cap K)\), que se tornam \(B_1\) e \(B_2\);
3. identificar os dois semiarcos de \(K\setminus(A\cap K)\), trocados por \(h\), cujo quociente é \(e_K\);
4. transportar para cada aresta os blocos de torção efetivamente atravessados, usando o diagrama marcado e a ação da involução;
5. só então escolher a projeção da curva \(\theta\) e construir a região pseudo-fundamental.

A operação 4 não pode ser feita apenas por simetria visual: exige acompanhar os ramos e as identificações do diagrama. Se a figura de Sakuma não contiver informação suficiente, devemos obter uma apresentação diagramática equivalente com eixo explicitamente marcado.

## 6. Estado dos resultados

- **Confirmado topologicamente:** o grafo \(\theta\) tem dois vértices e três arestas: dois arcos do eixo e um arco quociente do nó.
- **Confirmado na fonte secundária independente:** Snape descreve \(p(K)\) como uma aresta do grafo \(\theta\) e explica a construção do link de Sakuma a partir de \(p(\operatorname{Fix}(h))\) e \(p(l\cup h(l))\).
- **Confirmado no diagrama:** para \(I_1(2;1)\), há quatro caixas laterais \(-1\) e duas caixas centrais \(+2\).
- **Retirado:** o agrupamento dos seis blocos em três pares como se fossem as três arestas.
- **Retirada:** a contagem de quatro cruzamentos no quociente obtida por \(1+1+2\).
- **Em aberto:** a localização de cada bloco ao longo de \(B_1,B_2,e_K\), os dados de sobre/por baixo e a lista \((d_P,\varepsilon_P)\).
- **Não calculado:** o eta-polinômio direto de \(I_1(2;1)\).

## 7. Referências

- M. Snape, *Homological Invariants of Strongly Invertible Knots*, PhD thesis, University of Glasgow, 2018, §2.1.1, pp. 23–24, especialmente a descrição de \(B=p(\operatorname{Fix}(h))\), \(p(K)\) como uma aresta da curva \(\theta\), e Figura 2.2. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf
- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (1985), pp. 176–196, Figura 2.5 e algoritmo da Seção 2. https://math.cs.kitami.ac.jp/~kouno/paper/Sakuma1985.pdf
- Diário de pesquisa, Etapas 156–159.
