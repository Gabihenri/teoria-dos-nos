# Poder de distinção e limites dos invariantes clássicos

## 1. Pergunta e escopo

Um invariante topológico associa a cada nó ou enlace um objeto algébrico ou numérico que permanece constante sob isotopia ambiente. Se dois objetos recebem valores diferentes, eles não são isotópicos; se recebem o mesmo valor, em geral não se pode concluir que sejam isotópicos.

Este capítulo organiza exemplos já calculados no repositório para comparar número de componentes e números de ligação, grupo fundamental do complemento, polinômios de Alexander e Jones e invariante triplo de Milnor. As convenções dos polinômios são as dos capítulos anteriores e das Etapas 455, 502–504 e 555.

## 2. Hopf e unlink de duas componentes

O enlace de Hopf orientado tem
\[
\operatorname{lk}(H_1,H_2)=1
\]
para a orientação positiva escolhida. O unlink de duas componentes tem número de ligação zero. Portanto, o número de ligação já os distingue.

O grupo fundamental do complemento também os distingue:
\[
\pi_1(S^3\setminus H)\cong\mathbb Z^2,
\qquad
\pi_1(S^3\setminus U_2)\cong F_2.
\]
Os grupos têm a mesma abelianização, \(\mathbb Z^2\), mas não são isomorfos: o primeiro é abeliano e o segundo não.

Na convenção de Jones adotada no projeto,
\[
V_H(q)=-q^{1/2}-q^{5/2},
\qquad
V_{U_2}(q)=-(q^{1/2}+q^{-1/2}).
\]
Logo, também o polinômio de Jones separa esse par. O polinômio multivariável de Alexander do Hopf foi registrado como unidade na convenção da Etapa 513; esse fato não elimina a informação capturada pelo número de ligação ou pelo grupo fundamental.

## 3. Borromeu e unlink de três componentes

O enlace de Borromeu tem três componentes e satisfaz
\[
\operatorname{lk}(B_i,B_j)=0
\quad\text{para todo }i\ne j.
\]
O unlink de três componentes tem as mesmas três componentes e também todos os números de ligação par a par iguais a zero.

Assim, a matriz de números de ligação não distingue esses dois exemplos. Isso mostra que os dados par a par não descrevem toda a interação entre três componentes.

### 3.1. Invariante triplo de Milnor

Sob as orientações, o sistema de meridianos e a convenção de basing registrados na Etapa 497, o invariante triplo satisfaz
\[
|\mu_{123}(B)|=1.
\]
Para o unlink de três componentes, \(\mu_{123}=0\). Como os números de ligação par a par são nulos, o invariante triplo está definido sem a indeterminação usual por produtos desses números. O sinal depende das convenções de orientação e basing; a distinção entre zero e módulo um não depende da troca global de sinal.

Portanto, Milnor distingue os dois exemplos. A conclusão está restrita ao invariante e às convenções indicadas; não se afirma que um único coeficiente de Milnor classifique enlaces em geral.

### 3.2. Alexander e Jones

Na normalização multivariável da Etapa 455, o polinômio de Alexander do Borromeu é
\[
\Delta_B(x,y,z)=(x-1)(y-1)(z-1)
\]
até unidades de Laurent. A expressão é não nula e depende da convenção de apresentação e normalização descrita naquela etapa.

Para Jones, a Etapa 502 obteve, para o fecho da trança \((\sigma_1\sigma_2^{-1})^3\),
\[
V_B(q)=-q^3+3q^2-2q+4-2q^{-1}+3q^{-2}-q^{-3}.
\]
O unlink de três componentes tem polinômio diferente, conforme a comparação exata da Etapa 503. Portanto, Jones também distingue esses dois exemplos.

A identificação do fecho da trança como Borromeu foi auditada separadamente na Etapa 497. A soma de estados verifica o polinômio para a palavra de trança codificada; não identifica, sozinha, um enlace arbitrário.

## 4. Alexander não é suficiente: o pretzel \(P(-3,5,7)\)

Landvoy estuda a família de pretzel
\[
P(c,-2c-1,-2c+1)
\]
e prova que, para \(c\) ímpar negativo, o polinômio de Jones não é o do nó trivial, exceto no caso \(c=-1\). Tomando \(c=-3\), obtemos \(P(-3,5,7)\).

Para esse nó,
\[
\Delta_{P(-3,5,7)}(t)=1,
\qquad
V_{P(-3,5,7)}(t)\ne 1.
\]
O nó trivial também tem polinômio de Alexander igual a 1 e polinômio de Jones igual a 1. Logo, Alexander não distingue esse pretzel do nó trivial, enquanto Jones os distingue.

A demonstração de não trivialidade do Jones é a Proposição 5.1 do artigo de Landvoy. O repositório reproduz a especialização algébrica exata da prova; não apresenta essa conclusão como descoberta independente nem como cálculo completo, autônomo, de todos os coeficientes do Jones a partir do diagrama.

## 5. Quadro de comparação

| Par de objetos | Componentes / ligação par a par | Invariante que distingue | Lição |
|---|---|---|---|
| Hopf / unlink de 2 componentes | Duas componentes; ligação \(1\) contra \(0\) | Número de ligação, grupo fundamental e Jones | Um invariante elementar pode bastar para um par específico |
| Borromeu / unlink de 3 componentes | Três componentes; todos os números de ligação par a par são \(0\) | \(\mu_{123}\), Alexander multivariável e Jones, nas convenções registradas | Dados par a par não capturam toda a ligação |
| \(P(-3,5,7)\) / nó trivial | Uma componente em cada caso | Jones; Alexander é \(1\) para ambos | Alexander não detecta toda não trivialidade |

## 6. Hierarquia lógica das conclusões

1. **Valores diferentes de um invariante implicam não isotopia.** Isso decorre da própria invariância.
2. **Valores iguais não implicam isotopia.** O exemplo \(P(-3,5,7)\) e o nó trivial mostra que a igualdade de Alexander não é suficiente.
3. **Um conjunto de invariantes pode ser mais discriminante que cada membro isolado.** No par pretzel–trivial, o par \((\Delta,V)\) distingue os objetos porque \(V\) já os separa.
4. **Mais informação não significa classificação completa.** Os exemplos apresentados demonstram poder de distinção em pares específicos; não demonstram que Alexander, Jones, Milnor ou o grupo fundamental, isoladamente ou em conjunto, resolvam a classificação geral.
5. **A auditoria computacional não substitui a teoria.** Os scripts verificam expressões, apresentações e exemplos finitos especificados. A invariância geral depende dos teoremas matemáticos correspondentes.

## 7. Estado epistemológico e rastreabilidade

**Resultados clássicos utilizados**
- invariância do número de ligação;
- interpretação do grupo fundamental do complemento;
- teoria de Alexander–Fox e normalizações multivariáveis;
- construção do polinômio de Jones por colchete e tranças;
- invariantes de Milnor para enlaces com números de ligação par a par nulos.

**Resultados documentados no repositório**
- Etapa 455: Alexander multivariável dos Borromeanos;
- Etapa 497: identificação do Borromeu e \(\mu_{123}\);
- Etapa 502: Jones do Borromeu;
- Etapas 503–504: comparação e síntese cruzada;
- Etapa 555: auditoria de normalizações;
- fundamentals/alexander-jones-pretzel-comparison.md: comparação Landvoy para \(P(-3,5,7)\);
- fundamentals/linking-number-hopf-unlink.md: número de ligação.

**Limitações preservadas**
- O sinal de \(\mu_{123}\) depende das convenções de orientação e basing.
- O polinômio multivariável de Alexander é apresentado até unidade de Laurent.
- Os cálculos computacionais cobrem as apresentações codificadas, não diagramas arbitrários.
- A comparação não estabelece completude de qualquer invariante.
- Não há alegação de originalidade ou prioridade.

## Referências

- R. A. Landvoy, “The Jones polynomial of pretzel knots and links”, *Topology and its Applications* 83 (1998), 135–147, DOI: 10.1016/S0166-8641(97)00100-4.
- J. W. Alexander, “Topological Invariants of Knots and Links”, *Transactions of the American Mathematical Society* 30 (1928), 275–306.
- R. H. Fox, “Free Differential Calculus. I. Derivation in the Free Group Ring”, *Annals of Mathematics* 57 (1953), 547–560.
- V. F. R. Jones, “A Polynomial Invariant for Knots via von Neumann Algebras”, *Bulletin of the American Mathematical Society* 12 (1985), 103–111.
- J. Milnor, “Link Groups”, *Annals of Mathematics* 59 (1954), 177–195.
