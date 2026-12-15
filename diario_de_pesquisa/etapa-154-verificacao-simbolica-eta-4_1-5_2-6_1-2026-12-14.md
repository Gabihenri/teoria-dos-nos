# Etapa 154 — Verificação simbólica de eta para 4₁, 5₂ e 6₁ — 14/12/2026

## 1. Objetivo

Executar substituições independentes na Proposição 2.3 de Sakuma para os dois modelos \(I_1\) associados a \(4_1\), \(5_2\) e \(6_1\). Comparar todos os coeficientes de grau maior que dois com a tabela do apêndice. O termo \(r(t)\), de grau no máximo dois, não pode alterar esses coeficientes.

Esta etapa também corrige uma insuficiência da Etapa 153: comparar apenas o coeficiente de maior grau em \(6_1\) não era uma auditoria coeficiente a coeficiente.

## 2. Convenções e modelos corretos

Pela Proposição 3.6, para \(p/q=[a_1,\ldots,a_n]\) com todos \(a_i\) pares e \(q^2\not\equiv1\pmod p\), os modelos são:
\[
I_1(a_1,a_3,\ldots,a_{n-1};a_2/2,a_4/2,\ldots,a_n/2)
\]
e
\[
I_1(-a_n,-a_{n-2},\ldots,-a_2;
-a_{n-1}/2,-a_{n-3}/2,\ldots,-a_1/2).
\]

A tabela do apêndice fornece:
- \(4_1=K(5,2)\), \(5/2=[2,2]\);
- \(5_2=K(7,2)\), \(7/2=[4,-2]\);
- \(6_1=K(9,2)\), \(9/2=[4,2]\).

Portanto:
\[
\begin{array}{c|c|c}
K&\text{primeiro modelo}&\text{segundo modelo}\\\hline
4_1&I_1(2;1)&I_1(-2;-1)\\
5_2&I_1(4;-1)&I_1(2;-2)\\
6_1&I_1(4;1)&I_1(-2;-2)
\end{array}
\]

A identificação dos modelos foi refeita diretamente a partir da Proposição 3.6, sem usar a frase abreviada da nota do apêndice como substituta da fórmula.

## 3. Regra de cálculo

Usamos literalmente:
\[
c=2c'+\delta,\qquad \delta\in\{0,1\},\qquad
\varepsilon=(-1)^\delta,
\]
e, para \(n=1\),
\[
\eta(t)=-\{c'D(\varepsilon\alpha)+
\delta W(\varepsilon^2\alpha)\}+r(t).
\]
Como \(\varepsilon^2=1\), o argumento de \(W\) é \(\alpha\), enquanto o argumento de \(D\) é \(\varepsilon\alpha\). Além disso, \(D(-a)=D(a)\).

As funções são:
\[
D(a)=x_{-a}+x_a,\qquad
W(a)=\sum_{j=1}^{a}D(j)\quad(a\geq1),
\]
\[
W(-1)=W(0)=0,\qquad
W(a)=-\sum_{j=1}^{|a|-1}D(j)\quad(a\leq-2),
\]
\[
x_a=t^{a-1}-2t^a+t^{a+1}.
\]

A comparação abaixo registra apenas os coeficientes \(t^k\), \(k\geq3\). Eles são imunes a qualquer escolha de \(r(t)\) com grau no máximo dois.

## 4. Substituições

### 4.1 \(4_1\)

Primeiro modelo \(I_1(2;1)\):
\[
c'=0,\quad\delta=1,\quad\varepsilon=-1,
\]
\[
\eta=-W(2)+r=-(D(1)+D(2))+r.
\]
Coeficiente de grau alto:
\[
[t^3]\eta=-1.
\]
A tabela atribui ao primeiro modelo \([2,-1,-1,1]\), cujo coeficiente \(t^3\) é \(+1\).

Segundo modelo \(I_1(-2;-1)\):
\[
c'=-1,\quad\delta=1,\quad\varepsilon=-1,
\]
\[
\eta=D(2)+D(1)+r,
\]
e \([t^3]\eta=+1\), enquanto a tabela atribui \([-2,1,1,-1]\), cujo coeficiente \(t^3\) é \(-1\).

Assim, os dois modelos de \(4_1\) apresentam sinais opostos entre a substituição literal e a atribuição do apêndice.

### 4.2 \(5_2\)

Primeiro modelo \(I_1(4;-1)\):
\[
c'=-1,\quad\delta=1,\quad\varepsilon=-1,
\]
\[
\eta=D(4)-W(4)+r
=-(D(1)+D(2)+D(3))+r.
\]
Logo:
\[
[t^3]\eta=+1,\quad[t^4]\eta=-1,\quad[t^5]\eta=0.
\]
A tabela atribui \([2,-1,0,1,0,-1]\), que tem:
\[
[t^3]=+1,\quad[t^4]=0,\quad[t^5]=-1.
\]
Portanto, há divergência nos graus quatro e cinco. O maior grau previsto pela fórmula é quatro, enquanto o apêndice registra grau cinco. \(r(t)\) não pode explicar a diferença.

Segundo modelo \(I_1(2;-2)\):
\[
c'=-1,\quad\delta=0,\quad\varepsilon=1,
\]
\[
\eta=D(2)+r.
\]
Assim, \([t^3]\eta=+1\), em concordância com o segundo polinômio da tabela, \([4,-1,-2,1]\), cujo coeficiente \(t^3\) é \(+1\).

### 4.3 \(6_1\)

Primeiro modelo \(I_1(4;1)\):
\[
c'=0,\quad\delta=1,\quad\varepsilon=-1,
\]
\[
\eta=-W(4)+r.
\]
Os coeficientes são:
\[
[t^3]\eta=0,\quad[t^4]\eta=+1,\quad[t^5]\eta=-1.
\]
Eles coincidem com os coeficientes correspondentes de \([-2,1,0,0,1,-1]\).

Segundo modelo \(I_1(-2;-2)\):
\[
c'=-1,\quad\delta=0,\quad\varepsilon=1,
\]
\[
\eta=D(2)+r,
\]
com \([t^3]\eta=+1\), em concordância com \([4,-1,-2,1]\).

Logo, os dois modelos de \(6_1\) passam na comparação de todos os coeficientes de grau maior que dois.

## 5. Quadro comparativo

\[
\begin{array}{c|c|c|c}
\text{Nó e modelo}&\text{Proposição 2.3}&\text{Apêndice}&\text{Resultado}\\\hline
4_1,\ I_1(2;1)&t^3=-1&t^3=+1&\text{diverge}\\
4_1,\ I_1(-2;-1)&t^3=+1&t^3=-1&\text{diverge}\\
5_2,\ I_1(4;-1)&(t^3,t^4,t^5)=(1,-1,0)&(1,0,-1)&\text{diverge}\\
5_2,\ I_1(2;-2)&t^3=+1&t^3=+1&\text{coincide}\\
6_1,\ I_1(4;1)&(0,1,-1)&(0,1,-1)&\text{coincide}\\
6_1,\ I_1(-2;-2)&t^3=+1&t^3=+1&\text{coincide}
\end{array}
\]

A tabela compara somente coeficientes de grau pelo menos três, de modo que não depende da determinação do termo \(r(t)\).

## 6. Consequências

1. A inconsistência de \(4_1\) não é eliminada pela convenção de meia-volta da Figura 2.5: os parâmetros dos modelos foram tomados exatamente como prescritos pela Proposição 3.6.
2. A divergência de \(5_2\) é mais forte que uma simples troca global de sinal: o grau máximo da expressão obtida pela fórmula é menor que o grau máximo do polinômio tabelado.
3. A concordância dos dois modelos de \(6_1\) mostra que não há uma inversão global de sinal aplicável à fórmula inteira ou à tabela inteira.
4. Não se pode concluir que a Proposição 2.3 esteja errada em geral, nem que o apêndice esteja errado em geral. A incompatibilidade é localizada nos modelos comparados de \(4_1\) e no primeiro modelo de \(5_2\).
5. Não se deve atribuir \(H\) ou \(G\) a \(h_1,h_2\) com base nesses sinais.

## 7. Auditoria da tese de Giovanni Framba (2022)

O registro institucional da Università di Pisa confirma a existência da dissertação de Giovanni Framba, *Equivariant concordance and 2-bridge knots*, defendida em 28/10/2022. O resumo afirma expressamente que a dissertação apresenta uma prova da fórmula de Sakuma, exemplos de aplicação e uma tabela de eta-polinômios de nós 2-bridge até nove cruzamentos.

O arquivo PDF de 4,61 MB é indicado como integralmente consultável no repositório institucional. Entretanto, nesta sessão, o endereço direto do PDF não foi disponibilizado para leitura pelo extrator; somente o registro e o resumo institucional foram acessíveis. Portanto, ainda não verificamos o texto da prova, os exemplos ou a tabela da dissertação. Não afirmamos que Framba detectou ou corrigiu as discrepâncias.

Registro institucional:
https://etd.adm.unipi.it/theses/available/etd-10122022-153438/

## 8. Estado dos resultados

- **Verificado simbolicamente:** as seis substituições acima, incluindo todos os coeficientes de grau pelo menos três.
- **Confirmado por comparação com o apêndice:** ambos os modelos de \(6_1\) coincidem nessa faixa de graus.
- **Incompatibilidade localizada:** os dois modelos tabelados de \(4_1\) e o primeiro modelo de \(5_2\).
- **Sem explicação demonstrada:** a origem dessas diferenças.
- **Fonte secundária identificada, ainda não lida integralmente:** dissertação de Framba (2022), que prova a fórmula de Sakuma e contém tabela de exemplos.
- **Não determinado:** a correspondência individual entre \(H,G\) e as duas inversões de Sakuma; o puncture especial \(*\).

## 9. Próxima etapa

A Etapa 155 deve obter e ler o PDF integral de Framba (2022), localizar a demonstração da fórmula e extrair a tabela de eta-polinômios para \(4_1\), \(5_2\) e \(6_1\). A comparação deve ser feita entre três objetos separados: fórmula de Sakuma, tabela de Sakuma e cálculo/tabela de Framba. Se a dissertação reproduzir os valores do apêndice, isso será evidência de tradição bibliográfica, mas não resolverá por si só a substituição algébrica; se corrigir a fórmula ou os valores, devemos identificar exatamente a convenção ou o passo corrigido.

Até essa verificação, a identificação de \(H\) e \(G\) permanece suspensa.
