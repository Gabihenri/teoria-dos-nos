# Etapa 226 — Produto de Massey triplo dos Borromeanos e o invariante de Milnor — 15/12/2026

## 1. Objetivo

A Etapa 225 mostrou que o produto cup
\[
H^1(G;\mathbb Z)\otimes H^1(G;\mathbb Z)\longrightarrow H^2(G;\mathbb Z)
\]
é nulo. Agora examinamos a operação de ordem superior que distingue o complemento dos Borromeanos do complemento do enlace trivial.

Sejam \(\alpha_1,\alpha_2,\alpha_3\in H^1(M;\mathbb Z)\) as classes meridianas, onde \(M\) é o exterior compacto dos Borromeanos e \(M\simeq K(G,1)\), conforme a Etapa 219.

## 2. Definição e indeterminação

Como os números de ligação par a par são zero, todos os produtos
\[
\alpha_i\smile\alpha_j=0
\]
em \(H^2(M;\mathbb Z)\). Em particular, os produtos consecutivos necessários para definir
\[
\langle\alpha_1,\alpha_2,\alpha_3\rangle
\subseteq H^2(M;\mathbb Z)
\]
se anulam.

A indeterminação usual do produto triplo é
\[
\alpha_1\smile H^1(M;\mathbb Z)
+H^1(M;\mathbb Z)\smile\alpha_3.
\]
Como o produto cup inteiro em grau um é zero (Etapa 225), essa indeterminação é o subgrupo zero. Portanto, o produto de Massey é um único elemento, não apenas uma classe módulo um subgrupo não trivial.

## 3. Valor para os Borromeanos

O resultado clássico de W. S. Massey em *Higher Order Linking Numbers* aplica-se diretamente ao complemento de três círculos com números de ligação par a par nulos. Massey prova que, para uma permutação \((i,j,k)\), a imagem na cohomologia da fronteira do produto
\[
\langle\alpha_i,\alpha_j,\alpha_k\rangle
\]
tem a forma
\[
m_{ik}(\mu_i-\mu_k),
\]
onde \(\mu_i\) são os geradores orientados de \(H^2(T_i^2;\mathbb Z)\) nas três componentes de fronteira.

Na aplicação explícita aos anéis Borromeanos, o mesmo artigo calcula
\[
|m_{ik}|=1.
\]
Assim, para a ordem \((1,2,3)\), a restrição à fronteira é
\[
\boxed{
\left.\langle\alpha_1,\alpha_2,\alpha_3\rangle\right|_{\partial M}
=\pm(\mu_1-\mu_3).
}
\]
O sinal depende das orientações e da convenção de definição do produto de Massey. O módulo do coeficiente é inequívoco: um.

Pela sequência exata do par \((M,\partial M)\), a aplicação
\[
H^2(M;\mathbb Z)\longrightarrow H^2(\partial M;\mathbb Z)\cong\mathbb Z^3
\]
é injetiva e sua imagem é o subgrupo de vetores cuja soma das coordenadas é zero. Portanto, a fórmula acima determina um elemento não nulo e primitivo de \(H^2(M;\mathbb Z)\cong\mathbb Z^2\).

## 4. Relação com o invariante de Milnor

O primeiro invariante de Milnor que não é forçado pelos números de ligação par a par é o invariante triplo \(\overline\mu_{123}\). Para os Borromeanos,
\[
|\overline\mu_{123}|=1.
\]
O teorema de Massey identifica, a menos de convenções de sinal, esse número com o coeficiente \(m_{ik}\) que descreve o produto triplo. Portanto, o produto de Massey acima é a manifestação cohomológica da ligação de ordem três.

A informação é genuinamente superior ao anel de cohomologia: o anel tem produtos de grau um nulos, mas o produto triplo não se anula. Isso impede que o complemento dos Borromeanos seja homotopicamente equivalente ao complemento do enlace trivial de três componentes.

## 5. Auditoria da indeterminação e da classe de fronteira

O script `scripts/borromean_massey_lattice.py` audita somente as consequências aritméticas da fórmula topológica:
1. o grupo de fronteira \(H^2(\partial M;\mathbb Z)\) é modelado por \(\mathbb Z^3\);
2. o subgrupo imagem de \(H^2(M)\) é o núcleo da soma das coordenadas;
3. o vetor \((1,0,-1)\) pertence a esse núcleo e é primitivo;
4. o subgrupo de indeterminação é zero quando os produtos cup em grau um são zero.

**Limite da auditoria:** o programa não calcula cociclos singulares nem deriva o produto de Massey a partir das derivadas de Fox. O valor \(\pm(1,0,-1)\) vem do teorema topológico de Massey e da avaliação geométrica do enlace. Não apresentamos uma construção cochain-level como se já estivesse feita.

## 6. Classificação das conclusões

**Estabelecido por teorema publicado aplicado ao enlace Borromeano:**
- o produto triplo das três classes meridianas está definido;
- a indeterminação é zero;
- seu valor é não nulo e primitivo;
- a coordenada de fronteira para a ordem \((1,2,3)\) é \(\pm(1,0,-1)\);
- o coeficiente absoluto coincide com \(|\overline\mu_{123}|=1\).

**Ainda não realizado nesta pesquisa:**
- representantes explícitos de cociclos e cochains de homotopia na resolução de Fox de duas células;
- derivação do produto triplo diretamente a partir da apresentação \(G=\langle a,b,c\mid r,s\rangle\);
- cálculo de produtos de Massey com coeficientes locais;
- comparação de tais operações entre os módulos de \(D_8,Q_8,S_3\).

Não há alegação de originalidade ou prioridade. O resultado clássico está explicitamente atribuído a Massey.

## 7. Referências e auditoria bibliográfica

- W. S. Massey, “Higher Order Linking Numbers”, *Journal of Knot Theory and Its Ramifications* **7** (1998), no. 3, 393–414, DOI: 10.1142/S0218216598000206. O texto reproduz a análise clássica: §1 introduz o exemplo Borromeano; §3, Teorema 3.1, descreve a classe em cohomologia da fronteira; §4, pp. 191–192, calcula \(|m_{ik}|=1\) para os Borromeanos. Versão de conferência: *Conference on Algebraic Topology*, 1969, pp. 174–205.
- Y. Harpaz e O. Wittenberg, “The Massey Vanishing Conjecture for Number Fields”, introdução, para uma exposição moderna do exemplo de Massey e da distinção entre o anel de cohomologia e a estrutura diferencial graduada.
- K. T. Morishita, *Knots and Primes: An Introduction to Arithmetic Topology*, Springer, 2011, Exemplo 8.9 e Observação 8.10, para a relação entre os invariantes de Milnor e produtos de Massey.
- Etapas 219 e 225 deste diário: modelo assférico do exterior e anulação do produto cup trivial.

## 8. Próxima etapa

Construir representantes explícitos de cochains para \(\alpha_1,\alpha_2,\alpha_3\) e cochains primitivas dos produtos cup nulos, compatíveis com a resolução de Fox. Em seguida, calcular o cociclo de grau dois que representa o produto triplo e comparar sua classe com \(\pm(\mu_1-\mu_3)\). A prova deve incluir a convenção de módulos, a diagonal ou produto em cochains utilizado e a verificação de independência da escolha de representantes.
