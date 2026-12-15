# Etapa 151 — Segunda inversão forte, pontos fixos e critério eta de Sakuma — 14/12/2026

## 1. Objetivo

A Etapa 150 realizou a involução marcada \(H\) por uma meia-volta hiperbólica global e localizou sua componente fixa periférica entre \(m_{11}\) e \(m_4\). Nesta etapa calculamos, diretamente no link cusp, a ação da outra involução forte:
\[
G=F^2H.
\]
O resultado distingue geometricamente as duas inversões por seus conjuntos de pontos fixos no toro periférico. Em seguida, auditamos a convenção de Sakuma para os dois modelos de \(4_1\) e identificamos o invariante que pode decidir qual deles corresponde a \(H\).

## 2. Dados combinatórios e convenção

Usamos as colagens da Etapa 138 e os automorfismos marcados da Etapa 139:
\[
F|_{T_0}=(1,2,3,0),\quad F|_{T_1}=(2,3,1,0),
\]
\[
H:T_0\to T_1=(0,3,1,2),\quad
H:T_1\to T_0=(0,2,3,1).
\]
As tuplas listam as imagens dos vértices locais \(0,1,2,3\).

Como \(F^4=H^2=1\) e \(HFH=F^{-1}\), temos \(F^2\) central e:
\[
G^2=(F^2H)^2=1.
\]
Pela classificação de Snape/Sakuma e pelo subgrupo que preserva a orientação ambiente, \(H\) e \(G\) são as duas inversões fortes distintas do figure-eight. Ambas preservam a orientação ambiente; \(F^2\) é a simetria periódica de ordem dois.

## 3. A ação local de G

Calculando os quadrados das permutações de \(F\):
\[
F^2|_{T_0}=(2,3,0,1),\qquad
F^2|_{T_1}=(1,0,3,2).
\]
Compondo \(F^2\circ H\), obtemos:
\[
\boxed{G:T_0\to T_1=(1,2,0,3),}
\]
\[
\boxed{G:T_1\to T_0=(2,0,1,3).}
\]
A composição das duas tuplas é a identidade, confirmando \(G^2=1\) diretamente nos vértices locais.

## 4. Cálculo no link cusp

Um canto do link é \((t,v,w)\), com \(t\in\{0,1\}\) e \(v\ne w\). Sob \(G\):
\[
(t,v,w)\longmapsto
(1-t,q_t(v),q_t(w)),
\]
onde:
\[
q_0=(1,2,0,3),\qquad q_1=(2,0,1,3).
\]

Aplicando a regra às 24 classes de cantos da Etapa 138, obtemos:
\[
\boxed{Q_0\leftrightarrow Q_2,\qquad Q_1\mapsto Q_1,\qquad Q_3\mapsto Q_3.}
\]
Portanto, \(Q_1\) e \(Q_3\) são dois pontos fixos de \(G\).

### 4.1 As doze classes de lados

Representamos um lado do link por \((t,v;i)\): o lado do triângulo cusp no vértice local \(v\), contido na face oposta ao vértice \(i\), com \(v\ne i\). A colagem de faces identifica:
\[
(0,v;i)\sim(1,p_i(v);j_i),
\]
onde \((i,j_i,p_i)\) são os dados da Etapa 138.

A ação de \(G\) nas doze classes de lados tem exatamente duas classes invariantes:

\[
\mathcal E_a=
\{(T_0,0;1),(T_1,1;2)\},
\]
\[
\mathcal E_b=
\{(T_0,2;3),(T_1,0;3)\}.
\]

A primeira classe tem extremos nos cantos:
\[
(T_0,0,2),\ (T_0,0,3),
\]
ambos pertencentes a \(Q_1\). A ação de \(G\) os troca:
\[
(T_0,0,2)\longleftrightarrow(T_1,1,0),\qquad
(T_0,0,3)\longleftrightarrow(T_1,1,3).
\]
Logo, o único ponto fixo nessa aresta é seu ponto médio, que denotamos \(\mu_a\).

A segunda classe tem extremos:
\[
(T_0,2,0),\ (T_0,2,1),
\]
ambos pertencentes a \(Q_3\). Também são trocados por \(G\):
\[
(T_0,2,0)\longleftrightarrow(T_1,0,1),\qquad
(T_0,2,1)\longleftrightarrow(T_1,0,2).
\]
Seu único ponto fixo é o ponto médio \(\mu_b\).

As outras dez classes de lados são permutadas em cinco pares. Os oito triângulos cusp são trocados entre \(T_0\) e \(T_1\), de modo que nenhum interior de face contém ponto fixo. Portanto:
\[
\boxed{\operatorname{Fix}(G|T^2)=\{Q_1,Q_3,\mu_a,\mu_b\}.}
\]

Este cálculo é independente da localização hiperbólica do eixo: decorre apenas da ação simplicial marcada sobre o link e das identificações de face.

## 5. Comparação direta das duas inversões

Reunimos os resultados:

| Involução | Dois vértices fixos no link | Dois pontos médios fixos |
|---|---|---|
| \(H\) | \(Q_0,Q_2\) | \(m_{11},m_4\) |
| \(G=F^2H\) | \(Q_1,Q_3\) | \(\mu_a,\mu_b\) |

Para \(H\), a Etapa 150 identificou uma componente fixa hiperbólica que liga \(m_{11}\) a \(m_4\); a outra componente liga \(Q_0\) a \(Q_2\). Para \(G\), esta etapa determina os quatro pontos fixos, mas ainda não atribui, por cálculo de eixo global, qual par de pontos pertence a cada uma das duas componentes fixas do exterior truncado.

Assim, as duas inversões estão separadas no toro periférico por conjuntos de pontos fixos disjuntos. Não são a mesma involução com uma mudança de coordenadas periféricas.

## 6. Auditoria da classificação de Sakuma para \(4_1\)

O figure-eight é o 2-bridge knot \(K(5,2)\), e:
\[
\frac52=[2,2],\qquad 2^2=4\not\equiv1\pmod5.
\]
Pela Proposição 3.6(1) de Sakuma, as duas inversões fortes são representadas pelos modelos:
\[
\boxed{I_1(2;1)\quad\text{e}\quad I_1(-2;-1).}
\]
A primeira forma corresponde à primeira expressão geral da proposição; a segunda à expressão com os coeficientes em ordem reversa e sinais trocados.

A tabela do apêndice de Sakuma explicita que o primeiro polinômio \(\eta\) corresponde ao primeiro modelo e o segundo ao segundo modelo. Para \(4_1\), registra:
\[
\boxed{\eta_1(t)=[2,-1,-1,1],}
\]
\[
\boxed{\eta_2(t)=[-2,1,1,-1]=-\eta_1(t).}
\]
A Proposição 3.4(2) explica a oposição de sinais: para um nó anfiquiral com período dois, as duas inversões inequivalentes são relacionadas por espelhamento fortemente invertido.

Portanto, a identificação individual de \(H\) com o primeiro ou o segundo modelo pode ser resolvida se calcularmos \(\eta_{(4_1,H)}\) a partir da curva \(\theta(4_1,H)\), ou por outro invariante orientado cuja convenção esteja explicitamente alinhada à de Sakuma.

## 7. Por que os pontos fixos ainda não escolhem o rótulo 1 ou 2

Os conjuntos:
\[
\{Q_0,Q_2,m_4,m_{11}\}
\quad\text{e}\quad
\{Q_1,Q_3,\mu_a,\mu_b\}
\]
são dados geométricos marcados da triangulação \(m004\). Entretanto, a proposição de Sakuma rotula os dois modelos pela apresentação racional e pelos diagramas de suas construções. Para comparar as duas listas é necessário um mapa marcado que leve:
1. os quatro pontos do toro cusp ao conjunto de quatro extremos do tangle quociente;
2. os dois arcos fixos do exterior às duas componentes do eixo no diagrama de Sakuma;
3. a orientação do nó e a orientação ambiente às convenções do diagrama;
4. a marcação periférica (meridiano/longitude) ao enquadramento racional \(I_1(a;b)\).

Sem esse transporte, dizer que \(H\) é \(h_1\) ou \(h_2\) a partir da posição visual de \(m_4\) ou \(Q_0\) seria arbitrário.

A estratégia mais objetiva é calcular \(\eta\) para \(H\) e \(G\) a partir dos diagramas de \(\theta\)-curva construídos com a triangulação marcada. O resultado deve ser exatamente um dos dois polinômios acima. O cálculo precisa seguir a convenção de Sakuma para orientar a curva fixa, escolher o ponto-base \(\infty\) e indexar os arcos do pseudo-domínio fundamental; inverter uma dessas convenções pode trocar o sinal ou a identificação.

## 8. Resultado e classificação

- **Demonstrado:** \(G=F^2H\) é a segunda involução forte, distinta de \(H\), no subgrupo que preserva a orientação ambiente.
- **Demonstrado por cálculo combinatório:** \(\operatorname{Fix}(G|T^2)=\{Q_1,Q_3,\mu_a,\mu_b\}\).
- **Demonstrado por cálculo combinatório:** \(H\) e \(G\) têm conjuntos de pontos fixos periféricos disjuntos.
- **Confirmado na fonte primária:** \(4_1=K(5,2)\), \(5/2=[2,2]\), e \(2^2\not\equiv1\pmod5\).
- **Confirmado na fonte primária:** os modelos de Sakuma são \(I_1(2;1)\) e \(I_1(-2;-1)\).
- **Confirmado na fonte primária:** os polinômios \(\eta\) correspondentes são \([2,-1,-1,1]\) e \([-2,1,1,-1]\), respectivamente.
- **Não determinado:** qual dos dois polinômios é \(\eta_{(4_1,H)}\), e portanto se \(H=h_1\) ou \(h_2\).
- **Não determinado:** qual dos quatro pontos de cada conjunto fixo é o puncture especial \(*\) na construção apontada de KWZ.

## 9. Próxima etapa

A Etapa 152 deve construir a curva \(\theta(4_1,H)\) e \(\theta(4_1,G)\) a partir dos dois eixos fixos e calcular seus polinômios \(\eta\) com o algoritmo original de Sakuma. O primeiro objetivo operacional é produzir uma projeção orientada do quociente, identificar os arcos do pseudo-domínio fundamental e conferir cada cruzamento e seu sinal. A saída será comparada com os dois polinômios publicados. Só então poderemos atribuir \(h_1/h_2\).

Em paralelo, a marcação do puncture especial deve continuar como problema separado: a escolha de \(*\) não é determinada pelo polinômio \(\eta\).

## 10. Referências

- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (1985), pp. 176–196: definição de equivalência, Proposição 3.4(2), Proposição 3.6(1), apêndice (tabela de 2-bridge knots). https://math.cs.kitami-it.ac.jp/~kouno/paper/Sakuma1985.pdf
- M. Snape, *Homological Invariants of Strongly Invertible Knots*, PhD thesis, University of Glasgow, 2018, Definição 1.2.1, Exemplo 1.1.40 e Exemplo 1.2.12. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf
- E. Kang e J. H. Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, *Geometry & Topology Monographs* 7 (2004), §5. https://arxiv.org/abs/math/0410541
- Diário de pesquisa, Etapas 138–150.
