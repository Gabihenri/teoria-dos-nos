# Etapa 158 — Especialização da Figura 2.5 para I₁(2;1): correção diagramática — 14/12/2026

## 1. Motivação e correção da Etapa 157

A inspeção visual direta da página 184 do artigo de Sakuma (PDF, página zero-indexada 8) revelou que a descrição da Etapa 157 simplificou em excesso o diagrama da Figura 2.5(a). A figura apresenta quatro caixas laterais e duas caixas centrais. Para \(n=1\), os índices \(n\) e \(1\) coincidem, mas as caixas continuam sendo posições distintas do diagrama.

Portanto, para \(I_1(2;1)\), não há apenas duas caixas laterais: há quatro caixas laterais, todas rotuladas \(-c_1=-1\), e duas caixas centrais, ambas rotuladas \(\alpha_1=2\).

Esta etapa corrige expressamente a descrição incompleta da Etapa 157. A estrutura abstrata de curva \(\theta\) descrita naquela etapa permanece válida; a contagem e disposição das caixas de torção é que precisam desta precisão.

## 2. Leitura literal da Figura 2.5(a)

A Figura 2.5(a), página impressa 184, mostra na linha superior, da esquerda para a direita:
\[
-c_n,\quad -c_1,\quad \alpha_1,\quad -c_1,\quad -c_n,
\]
e uma caixa inferior central \(\alpha_n\).

Para \(n=1\), temos \(c_n=c_1\) e \(\alpha_n=\alpha_1\). Assim, a especialização é:
\[
\boxed{-1,\ -1,\ +2,\ -1,\ -1}
\]
na linha superior, e mais uma caixa inferior:
\[
\boxed{+2}.
\]

A legenda da figura estabelece que uma caixa rotulada \(b\) representa \(b\) meias-voltas à direita (*b-right hand half twists*). Portanto:
- quatro caixas \(-1\): quatro meias-voltas à direita com sinal negativo;
- duas caixas \(+2\): quatro meias-voltas à direita com sinal positivo.

No total, o desenho contém oito ocorrências de meia-volta nos blocos de torção. Como cada meia-volta corresponde a um cruzamento no bloco, são oito ocorrências de cruzamento dentro dessas caixas. Esta contagem refere-se ao diagrama apresentado por Sakuma; não é uma afirmação de minimalidade do número de cruzamentos do nó, nem é a contagem dos double points da região pseudo-fundamental do algoritmo de \(\eta\).

## 3. Separação dos três níveis diagramáticos

É essencial distinguir:

1. **Diagrama do par \((K,h)\):** a Figura 2.5(a), com o eixo de inversão e as caixas de torção. É aqui que identificamos os seis blocos e as oito ocorrências de cruzamento nos blocos.
2. **Curva quociente \(\theta(K,h)\):** definida por
   \[
   \theta(K,h)=p(\operatorname{Fix}(h))\cup p(K).
   \]
   O quociente identifica os pontos permutados pela involução. A imagem do eixo e a imagem do nó formam uma curva com dois vértices e três arestas.
3. **Região pseudo-fundamental:** obtida a partir de uma projeção específica da curva \(\theta\), com a imagem do eixo como reta e os vértices no topo e na base. É nesta região, e somente nela, que o algoritmo de Sakuma conta os double points \(P\), atribui \(d_P\) e \(\varepsilon_P\), e forma \(\widetilde\eta\).

A contagem de oito cruzamentos nos twist boxes do primeiro nível não pode ser transportada diretamente para o terceiro nível. A passagem ao quociente pode identificar ramos e reorganizar a projeção; além disso, a região pseudo-fundamental depende da projeção escolhida no passo 1.

## 4. O que a especialização resolve

A inspeção corrige e fixa os seguintes dados do modelo \(I_1(2;1)\):
- dois blocos centrais distintos, superior e inferior, ambos com rótulo \(+2\);
- quatro blocos laterais distintos, todos com rótulo \(-1\);
- oito ocorrências de cruzamento nos blocos de torção;
- o eixo de inversão é o eixo vertical indicado na figura.

Isso é uma base concreta para redesenhar o par fortemente invertível e então efetuar o quociente. Não determina, por si só, a ordem de sobre/por baixo dos ramos na projeção da \(\theta\)-curva nem a lista de cruzamentos da região pseudo-fundamental.

## 5. O que permanece em aberto

Ainda não foi produzido um diagrama quociente com:
- os dois vértices identificados;
- as três arestas da \(\theta\)-curva destacadas;
- todos os cruzamentos da projeção e seus dados de sobre/por baixo;
- a faixa pseudo-fundamental com suas identificações;
- a indexação e orientação de cada arco.

Consequentemente, não calculamos \(\widetilde\eta\) nem \(\eta\) diretamente para \(I_1(2;1)\). Não inferimos os valores da Proposição 2.3 ou do apêndice a partir da contagem de torções.

Também permanece aberta a identificação de qual dos modelos \(I_1(2;1)\) e \(I_1(-2;-1)\) corresponde a cada uma das involuções \(H,G\) da triangulação \(m004\), assim como a identificação do puncture especial \(*\).

## 6. Próxima etapa

A Etapa 159 deve reconstruir o quociente da Figura 2.5(a) para \(n=1\), mantendo os seis blocos na posição correta. A operação deve ser feita em duas fases verificáveis:

1. redesenhar o diagrama simétrico do par, registrando os oito cruzamentos dos blocos e a ação da meia-volta sobre os ramos;
2. efetuar a identificação quociente, obtendo as três arestas da curva \(\theta\) e registrando explicitamente a projeção escolhida.

Só após essa figura estar marcada será possível construir a região pseudo-fundamental e enumerar os pares \((d_P,\varepsilon_P)\). Se a figura original não determinar algum dado de sobre/por baixo, isso deverá ser tratado como escolha adicional e justificado topologicamente.

## 7. Referências

- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (1985), pp. 176–196, Figura 2.5, p. 184; algoritmo de seis passos, pp. 181–182. https://math.cs.kitami.ac.jp/~kouno/paper/Sakuma1985.pdf
- Diário de pesquisa, Etapas 153, 156 e 157.
