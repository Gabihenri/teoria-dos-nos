# Etapa 550 — suficiência da órbita de sinal para isomorfismo dos grupos totais hiperbólicos — 15/12/2026

## Objetivo

Decidir se a condição necessária obtida nas etapas 548–549,
\[
[e']\in\{[e],-[e]\}\subset H^2(\Gamma_\Delta;\mathbb Z),
\]
é também suficiente para o isomorfismo abstrato dos grupos totais da família de cirurgias com \(\Delta\ge7\). O escopo é a família e as identificações canônicas já construídas; não se pretende classificar extensões centrais arbitrárias sem essas hipóteses.

## 1. Dados já estabelecidos

Para cada grupo da família, as etapas 543 e 548 fornecem a extensão central exata
\[
1\longrightarrow\langle h\rangle\cong\mathbb Z
\longrightarrow G_e
\overset{\pi}{\longrightarrow}\Gamma_\Delta
\longrightarrow1,
\]
com
\[
Z(G_e)=\langle h\rangle.
\]
O centro é característico. Portanto, qualquer isomorfismo entre grupos totais induz um isomorfismo dos quocientes e um automorfismo do núcleo, necessariamente \(h\mapsto h'^{\varepsilon}\), \(\varepsilon=\pm1\).

Para \(\Delta\ge7\), as etapas 549 e 542 mostram que a ação induzida pelos automorfismos do quociente sobre as classes consideradas é \(+I\) ou \(-I\). Logo a mesma órbita de sinal é uma condição necessária.

As coordenadas uniformes da etapa 546 identificam o grupo de classes com
\[
H^2(\Gamma_\Delta;\mathbb Z)\cong
\mathbb Z/g\oplus\mathbb Z,\qquad g=\gcd(6,\Delta),
\]
e a classe de cirurgia primitiva é
\[
[e_{p/q}]=(1,sP/g),\quad P=|p|>0,
\]
depois de normalizar \(p=P\), com \(p-6q=s\Delta\), \(s=\pm1\).

## 2. Lema de suficiência para extensões centrais

Usamos a classificação padrão das extensões centrais com núcleo e quociente identificados:
\[
1\to A\to E\to Q\to1,
\qquad A\subset Z(E),
\]
cujas classes são parametrizadas por \(H^2(Q;A)\).

Se duas classes \([e],[e']\in H^2(Q;\mathbb Z)\) satisfazem
\[
[e']=\varepsilon[e],\qquad \varepsilon\in\{\pm1\},
\]
então as extensões são equivalentes após aplicar o automorfismo
\[
\alpha_\varepsilon:\mathbb Z\to\mathbb Z,
\qquad n\mapsto\varepsilon n,
\]
ao núcleo e a identidade ao quociente. Pela classificação de extensões, existe um isomorfismo dos grupos totais que realiza esse par de mapas.

Em particular, a igualdade de classes dá equivalência de extensões; a igualdade após sinal também dá equivalência, pois a inversão do núcleo é um automorfismo permitido. Portanto:
\[
\boxed{[e']\in\{[e],-[e]\}
\Longrightarrow E_{e'}\cong E_e.}
\]

Este argumento é uma aplicação direta da classificação cohomológica, não uma inferência a partir de simulações. Ele prova suficiência sem precisar construir uma palavra explícita para o isomorfismo nas apresentações.

## 3. Critério necessário e suficiente na família hiperbólica

A necessidade vem das etapas 543, 548 e 549: um isomorfismo total preserva o centro característico, induz automorfismo do quociente triangular e atua nas classes por sinal.

A suficiência vem do lema da seção 2, tomando a identidade no quociente canônico e, se necessário, a inversão do gerador central.

Assim, para duas extensões da família com o mesmo \(\Delta\ge7\), temos:
\[
\boxed{
G_e\cong G_{e'}
\quad\Longleftrightarrow\quad
[e']=[e]\ \text{ou}\ [e']=-[e]
\text{ em }H^2(\Gamma_\Delta;\mathbb Z).
}
\]
A equivalência é relativa às identificações canônicas da base e do núcleo fixadas no diário. A etapa não afirma que todo isomorfismo total seja induzido pela identidade no quociente; afirma que a órbita de sinal é exatamente o critério de isomorfismo para esta família, pois é necessária e já é suficiente.

## 4. Consequência aritmética para as cirurgias primitivas

Fixe \(\Delta\ge7\), \(P=|p|>0\), e normalize \(p=P\). Para cada sinal \(s\), a única inclinação candidata é
\[
q_s=\frac{P-s\Delta}{6}.
\]
Ela existe e é primitiva exatamente quando
\[
P\equiv s\Delta\pmod6,
\qquad
\gcd(q_s,\Delta)=1.
\]
A classe é
\[
[e_s]=(1,sP/g),\qquad g=\gcd(6,\Delta).
\]

Se apenas um sinal é admissível, há uma única classe cirúrgica primitiva para o par \((\Delta,P)\). Se ambos são admissíveis, necessariamente \(3\mid\Delta\), portanto \(g=3\) ou \(g=6\). Nesse caso, as classes são
\[
(1,P/g),\qquad(1,-P/g).
\]
Suas órbitas conjuntas por sinal são disjuntas: a primeira coordenada passaria de \(1\) a \(-1\pmod g\), e \(1\not\equiv-1\pmod g\) para \(g=3,6\). Logo os dois grupos não são isomorfos.

Para \(g=2\), a aritmética da etapa 547 impede que os dois sinais sejam simultaneamente admissíveis. O caso \(P=0\) não ocorre no regime \(\Delta\ge7\), conforme a análise de primitividade da etapa 547.

## 5. Teorema de classificação resultante

Dentro da família hiperbólica de cirurgias primitivas considerada, com \(\Delta\ge7\), dois grupos totais são isomorfos se e somente se têm o mesmo \(\Delta\), o mesmo \(P=|p|\) e a mesma classe na órbita conjunta de sinal. Equivalentemente, para \(p=P>0\), os dados \((\Delta,P,s)\), restritos aos sinais aritmeticamente admissíveis, determinam o grupo até isomorfismo.

A recuperação de \(\Delta\) e \(P\) por invariantes intrínsecos do grupo foi estabelecida nas etapas 534 e 543. A distinção entre os dois sinais quando ambos são primitivos decorre da disjunção das órbitas na seção 4. A suficiência não é uma conjectura: decorre do lema de classificação das extensões centrais.

## 6. Verificação computacional

O verificador associado testa, em faixa finita de \(\Delta\) e \(P\):
- a existência de cada inclinação \(q_s\) por congruência;
- a equivalência da primitividade com \(\gcd(q_s,\Delta)=1\);
- a fórmula da classe \((1,sP/g)\);
- a impossibilidade de dois sinais para \(g=2\);
- a disjunção das órbitas quando os dois sinais são admissíveis para \(g=3,6\);
- o exemplo \((\Delta,P)=(9,3)\).

Esses testes são auditorias aritméticas de implementação. A suficiência cohomológica é demonstrada pela classificação de extensões centrais; não é provada por enumeração computacional.

## 7. Limites explícitos

- O teorema desta etapa cobre somente \(\Delta\ge7\), o regime hiperbólico.
- \(\Delta=6\) é euclidiano e permanece separado: a suficiência abstrata da órbita de sinal deve ser acompanhada de auditoria própria das ações do grupo triangular euclidiano e da identificação cohomológica.
- Os casos esféricos \(1\le\Delta\le5\) têm tratamento independente nas etapas 531–533.
- Não se afirma classificação de homeomorfismo dos espaços de cirurgia, apenas de isomorfismo abstrato dos grupos fundamentais da família.
- Não há alegação de originalidade ou prioridade; a bibliografia permanece preliminar e sujeita a auditoria.

## Conclusão

A órbita de sinal é necessária e suficiente para isomorfismo abstrato dos grupos totais na família hiperbólica estudada. A necessidade decorre da caracteristicidade do centro e da ação dos automorfismos do orbifold; a suficiência decorre da classificação de extensões centrais por \(H^2\), permitindo a inversão do núcleo. A classificação aritmética das cirurgias primitivas então distingue os sinais exatamente nos casos em que ambos existem.

## Próxima etapa

Tratar separadamente o caso euclidiano \(\Delta=6\): identificar o grupo triangular euclidiano, auditar seus automorfismos abstratos e determinar se a mesma suficiência de órbita vale para as extensões primitivas não esféricas restantes. Depois, consolidar o fecho da trilha antes da síntese geral do estudo.

## Homologação

CI aprovada: execução `49620894927`, job `verify` concluído com `success`.
