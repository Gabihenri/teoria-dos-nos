# Nó trivial e enlace de Hopf: exemplos fundamentais e invariantes

## 1. Objetivo e convenções

Este capítulo reúne dois exemplos básicos já estudados no caderno de pesquisa: o nó trivial e o enlace de Hopf positivo. Eles permitem testar, em situações controladas, a relação entre diagramas, movimentos de Reidemeister, grupos fundamentais e invariantes polinomiais.

Um **nó** é uma curva fechada simples embutida em \(S^3\); um **enlace** é uma união finita de tais curvas, duas a duas disjuntas. Diagramas são projeções regulares com informação de sobrecruzamento. O número de cruzamentos de um diagrama \(D\) será denotado por \(c(D)\), e o número mínimo entre todos os diagramas do tipo considerado por \(c(L)\).

As expressões de Jones abaixo usam a convenção fixada nas etapas 459–463 do diário:
\[
\delta=-A^2-A^{-2},\qquad
V_L(q)=(-A^3)^{-w(D)}\langle D\rangle,\qquad q=A^{-4}.
\]
Para Alexander, distinguimos o polinômio de nó, definido até unidades \(\pm t^k\) e apresentado na forma simétrica quando possível, do polinômio multivariável de enlace, também considerado até unidades de Laurent. Não se misturam especializações multivariáveis com normalizações univariáveis sem declarar a convenção.

## 2. O nó trivial

O **nó trivial** \(U\), ou *unknot*, é a classe de isotopia ambiente de uma circunferência que limita um disco embutido em \(S^3\). Seu diagrama mínimo é uma curva simples no plano, sem cruzamentos:
\[
c(U)=0.
\]

Uma volta desenhada em um arco não produz um novo tipo de nó: quando os dados de sobrecruzamento são compatíveis, ela é removida por um movimento de Reidemeister I. O arquivo diagramas/unknot-reidemeister-I.svg ilustra essa simplificação. O desenho é esquemático e não fixa sinal de cruzamento.

### 2.1. Invariantes polinomiais

Uma superfície de Seifert para \(U\) pode ser escolhida como um disco. Como \(H_1(D^2;\mathbb Z)=0\), a matriz de Seifert é a matriz vazia. Adotando a convenção \(\det(\varnothing)=1\), resulta
\[
\Delta_U(t)=1.
\]

No diagrama sem cruzamentos, o writhe é \(w(D)=0\), e o caso-base do colchete de Kauffman para uma única circunferência dá
\[
V_U(q)=1.
\]

Esses valores são consistentes com os verificadores de caso-base da Etapa 512. O script ali descrito não é um parser geral de diagramas: verifica a matriz vazia, a contagem de componentes e cruzamentos e a normalização dos valores.

## 3. O enlace de Hopf positivo

O enlace de Hopf \(H=K_1\cup K_2\) é o enlace de duas componentes representado pelo fecho da trança positiva de dois fios
\[
\widehat{\sigma_1^2}.
\]
Como a permutação associada a \(\sigma_1^2\) é a identidade, o fecho tem duas componentes. O diagrama esquemático correspondente está em diagramas/hopf-link.svg. **Ressalva visual e epistemológica:** o SVG foi revisado com orientação explícita e arcos locais alinhados às circunferências, mas permanece sob auditoria visual e matemática independente. A CI Stage 513 verifica o modelo abstrato do fecho da trança positiva, não a correspondência completa entre esse modelo e o SVG. Portanto, o sinal positivo dos cruzamentos é estabelecido aqui pela convenção abstrata da trança orientada; a figura não deve ser tratada como certificação visual desses sinais até a conclusão da auditoria.

### 3.1. Número de ligação

Orientamos as duas componentes de modo compatível com a trança positiva. O número de ligação é definido por
\[
\operatorname{lk}(K_1,K_2)
=\frac12\sum_{c\text{ misto}}\operatorname{sgn}(c),
\]
em que a soma percorre os cruzamentos entre componentes distintas. No diagrama de \(\widehat{\sigma_1^2}\), há dois cruzamentos mistos positivos. Portanto,
\[
\operatorname{lk}(K_1,K_2)=\frac12(1+1)=1.
\]

A troca da orientação de exatamente uma componente muda o sinal; o valor absoluto permanece igual a 1. Para o unlink de duas componentes, o número de ligação é zero. Assim, o Hopf não é isotópico ao unlink.

### 3.2. Minimalidade do número de cruzamentos

O diagrama apresentado tem dois cruzamentos. Para mostrar que esse número é mínimo, observamos que, em qualquer diagrama orientado de duas componentes, a soma dos sinais dos cruzamentos mistos é \(2\operatorname{lk}(K_1,K_2)\). Se houvesse no máximo um cruzamento total, haveria no máximo um cruzamento misto, e a soma teria módulo no máximo 1. Isso contradiz
\[
\left|2\operatorname{lk}(K_1,K_2)\right|=2.
\]
Logo \(c(H)\geq 2\). Como o diagrama de trança fornece \(c(D)=2\), concluímos
\[
c(H)=2.
\]
A conclusão depende da invariância do número de ligação e da fórmula diagramática indicada, não de uma inspeção visual isolada.

### 3.3. Exterior e grupo fundamental

O exterior do enlace de Hopf é homeomorfo a \(T^2\times I\). Como \(T^2\times I\) retrai por deformação sobre \(T^2\),
\[
\pi_1(S^3\setminus H)\cong \pi_1(T^2)
\cong \langle a,b\mid aba^{-1}b^{-1}=1\rangle
\cong \mathbb Z^2.
\]

Para o unlink de duas componentes, o grupo fundamental do complemento é o grupo livre \(F_2\). Embora ambos tenham abelianização \(\mathbb Z^2\), os grupos não são isomorfos: \(\mathbb Z^2\) é abeliano e \(F_2\) não é. Esse contraste mostra por que a abelianização, sozinha, perde informação.

### 3.4. Alexander multivariável

Na convenção multivariável adotada na Etapa 513, o recobrimento abeliano universal do exterior \(T^2\times I\) é \(\mathbb R^2\times I\), que é contrátil. O módulo de Alexander correspondente é nulo e seu polinômio de ordem é a unidade:
\[
\Delta_H(x,y)=1
\]
até unidades do anel de Laurent.

A descrição celular usada no verificador tem
\[
d_1=\begin{pmatrix}x-1&y-1\end{pmatrix},
\qquad
d_2=\begin{pmatrix}1-y\\x-1\end{pmatrix},
\]
e \(d_1d_2=0\). O registro da etapa explica a identificação do núcleo de \(d_1\) com a imagem de \(d_2\). O resultado deve ser lido na convenção multivariável declarada, sem confundi-lo com uma especialização univariável.

### 3.5. Jones

Para o fecho positivo de \(\sigma_1^2\), o writhe é \(w=2\), e o colchete calculado pela soma de estados é
\[
\langle H\rangle=-A^4-A^{-4}.
\]
Aplicando a normalização fixada na Seção 1,
\[
\boxed{V_H(q)=-q^{1/2}-q^{5/2}.}
\]
O unlink de duas componentes tem
\[
V_{U_2}(q)=-(q^{1/2}+q^{-1/2}).
\]
Portanto, nessa convenção, Jones distingue o Hopf positivo do unlink. O cálculo documentado reutiliza o motor de soma de estados para fechos de tranças; não é uma implementação independente para diagramas planares arbitrários.

## 4. Quadro comparativo

| Objeto | Componentes | Cruzamentos mínimos | Alexander | Jones |
|---|---:|---:|---|---|
| Nó trivial \(U\) | 1 | 0 | \(\Delta_U(t)=1\) | \(V_U(q)=1\) |
| Hopf positivo \(H\) | 2 | 2 | \(\Delta_H(x,y)=1\), multivariável e até unidades | \(-q^{1/2}-q^{5/2}\) |
| Unlink \(U_2\) | 2 | 0 | \(\Delta_{U_2}(x,y)=0\), na convenção multivariável padrão para enlaces separáveis | \(-(q^{1/2}+q^{-1/2})\) |

O quadro usa o polinômio multivariável de Alexander na convenção padrão em que enlaces separáveis com mais de uma componente têm polinômio zero. Assim, \(\Delta_H(x,y)\doteq1\) e \(\Delta_{U_2}(x,y)=0\). A unidade do Hopf não significa que seus demais dados sejam triviais: o número de ligação e o grupo fundamental também distinguem o Hopf do unlink. Unidades de Laurent continuam a ser desconsideradas para o Hopf.

## 5. O que os exemplos ensinam sobre invariantes

1. **Um invariante pode distinguir sem classificar.** O número de ligação separa o Hopf do unlink; isso não o torna um classificador completo de enlaces.
2. **O grupo fundamental pode reter informação que a abelianização perde.** Aqui, \(F_2\) e \(\mathbb Z^2\) têm a mesma abelianização, mas são grupos distintos.
3. **Normalização importa.** A expressão de Jones depende da variável e da convenção de cruzamento. A transformação por espelhamento é \(q\mapsto q^{-1}\) na convenção fixada.
4. **Testes computacionais têm escopo.** Os verificadores das etapas 512–515 e 555 confirmam identidades e exemplos codificados; não provam, por si, invariância geral nem processam diagramas arbitrários.
5. **Igualdade de polinômios não implica isotopia.** Alexander e Jones são invariantes poderosos, mas não completos.

## 6. Estado epistemológico e rastreabilidade

- **Resultados clássicos usados:** definição e propriedades do nó trivial; fórmula diagramática do número de ligação; descrição do exterior do Hopf; invariância dos polinômios de Alexander e Jones sob as convenções apropriadas.
- **Cálculos específicos documentados:** Etapa 512 (unknot), Etapas 513–515 (Hopf, grupo e apresentações), Etapas 554–555 (auditoria cruzada e normalizações).
- **Verificação computacional:** os registros citam execuções de CI aprovadas para os escopos específicos descritos em cada etapa. Isso valida os testes implementados, não substitui as demonstrações gerais.
- **Limitações preservadas:** diagramas SVG são esquemáticos; o cálculo de Jones está implementado para fechos de tranças codificados; a bibliografia avançada e algumas convenções de orientação ainda exigem cotejo editorial.
- **Não reivindicado:** novo teorema de classificação, completude dos invariantes, originalidade ou prioridade.

## Referências e registros internos

- J. W. Alexander, “Topological Invariants of Knots and Links”, *Transactions of the AMS* 30 (1928), 275–306.
- R. H. Fox, “Free Differential Calculus. I. Derivation in the Free Group Ring”, *Annals of Mathematics* 57 (1953), 547–560.
- L. H. Kauffman, “State Models and the Jones Polynomial”, *Topology* 26 (1987), 395–407.
- D. Rolfsen, *Knots and Links*.
- C. C. Adams, *The Knot Book*.

Registros internos: diario_de_pesquisa/etapa-512-no-trivial-2026-12-15.md, etapa-513-enlace-hopf-2026-12-15.md, etapa-514-grupo-fundamental-hopf-2026-12-15.md, etapa-515-apresentacoes-wirtinger-2026-12-15.md, etapa-554-auditoria-cruzada-fundamentos-invariantes-2026-12-15.md e etapa-555-auditoria-normalizacoes-alexander-jones-2026-12-15.md.
