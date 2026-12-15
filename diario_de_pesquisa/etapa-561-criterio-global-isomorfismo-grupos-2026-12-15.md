# Etapa 561 — auditoria final do critério global de isomorfismo — 15/12/2026

## Objetivo

Consolidar as Etapas 532–560 em um critério único de isomorfismo abstrato dos grupos fundamentais das cirurgias primitivas no nó trevo, com convenção periférica
\[
\alpha=p\mu+q\lambda,\qquad \gcd(p,q)=1,\qquad [f]=6\mu+\lambda.
\]
Definimos
\[
\Delta=|p-6q|,\qquad P=|p|.
\]
A inclinação é não orientada: \((p,q)\sim(-p,-q)\). Quando \(P>0\), escolhemos o representante com \(p=P>0\) e definimos o sinal
\[
s=\frac{p-6q}{\Delta}\in\{-1,+1\}\quad(\Delta>0).
\]

O resultado classifica os grupos fundamentais abstratos desta família. Não classifica as variedades por homeomorfismo nem difeomorfismo.

## 1. Enunciado global

Sejam \((p,q)\) e \((p',q')\) inclinações primitivas, e sejam \(G_{p/q}\) e \(G_{p'/q'}\) os grupos fundamentais dos preenchimentos correspondentes. Normalize cada par pela equivalência simultânea de sinal, escolhendo \(p>0\) quando \(p\ne0\), e \(q>0\) quando \(p=0\).

Então \(G_{p/q}\cong G_{p'/q'}\) se, e somente se, ocorre uma das seguintes alternativas:

**(A) Ramo redutível \(\Delta=0\).** Ambos têm \(\Delta=0\). Há uma única inclinação primitiva não orientada, representada por \((6,1)\), e o grupo é \(C_2*C_3\).

**(B) Ramo esférico \(1\le\Delta\le5\).** Temos
\[
\Delta=\Delta',\qquad P=P'.
\]
O sinal \(s\) não é um invariante adicional do grupo total: quando os dois sinais são admissíveis, a ação de automorfismos do núcleo finito leva uma classe geradora à outra.

**(C) Ramo euclidiano/hiperbólico \(\Delta\ge6\), \(P>0\).** Temos
\[
\Delta=\Delta',\qquad P=P',\qquad s=s'.
\]
A última condição só tem conteúdo quando os dois sinais são admissíveis. Se apenas um sinal é primitivo, ele é automaticamente determinado por \((\Delta,P)\). Se ambos são primitivos, as órbitas de extensão são disjuntas e os grupos não são isomorfos.

**(D) Inclinação longitudinal \(P=0\).** A primitividade força \(\Delta=6\), \(q=\pm1\), uma única inclinação não orientada e um único grupo. Este ramo não deve ser confundido com \(P>0\).

Não há isomorfismos entre ramos diferentes. A tabela de invariantes intrínsecos abaixo separa esses ramos.

## 2. Como os parâmetros são recuperados do grupo

### 2.1 Ramo \(\Delta=0\)

A Etapa 553, usando a cirurgia de Moser e Seifert–van Kampen, identificou
\[
M_{6/1}\cong L(2,3)\#L(3,2),\qquad
G_{6/1}\cong C_2*C_3.
\]
O grupo é infinito, não abeliano e tem centro trivial. A primitividade de \(p=6q\) força \((p,q)=\pm(6,1)\). Portanto há um único caso.

### 2.2 Ramo \(1\le\Delta\le5\)

O centro é cíclico finito. O quociente pelo centro é o grupo triangular orientado
\[
\Gamma_\Delta=\langle x,y,z\mid x^2=y^3=z^\Delta=xyz=1\rangle.
\]
Para \(\Delta=1\), o quociente é trivial e o grupo total é \(C_P\). Para \(2\le\Delta\le5\), os quocientes são, respectivamente,
\[
S_3,\quad A_4,\quad S_4,\quad A_5,
\]
de ordens \(6,12,24,60\). Essas ordens recuperam \(\Delta\). O tamanho do centro recupera \(P\): para \(\Delta=1\), \(|Z(G)|=P\); para \(2\le\Delta\le5\), \(|Z(G)|=2P\).

A classificação de extensões finitas da Etapa 559 completa a suficiência: em \(H^2(B_\Delta;C_P)\), as classes cirúrgicas são geradoras, e a ação de \(\operatorname{Aut}(C_P)\) é transitiva sobre os geradores. Portanto o sinal não separa grupos esféricos.

### 2.3 Ramo \(\Delta=6\)

O quociente pelo centro é o grupo triangular euclidiano \(p6\), virtualmente \(\mathbb Z^2\). O centro é infinito cíclico. A abelianização é
\[
G_{\mathrm{ab}}\cong
\begin{cases}
\mathbb Z,&P=0,\\
C_P,&P>0.
\end{cases}
\]
Assim, o quociente central identifica \(\Delta=6\), e a abelianização recupera \(P\).

Para \(P>0\), as duas classes cirúrgicas, quando ambas primitivas, são distintas sob a órbita conjunta de sinal em
\[
H^2(\Gamma_6;\mathbb Z)\cong\mathbb Z_6\oplus\mathbb Z.
\]
A Etapa 551 demonstra que a ação dos automorfismos relevantes é precisamente \(\{+I,-I\}\), de modo que \(s\) é necessário e suficiente como informação adicional.

Para \(P=0\), \(q=\pm1\) representa uma única inclinação não orientada e uma única classe.

### 2.4 Ramo \(\Delta\ge7\)

O quociente pelo centro é o grupo triangular hiperbólico \(\Gamma_\Delta\). Ele não é virtualmente abeliano, ao contrário do quociente euclidiano. Seus subgrupos finitos máximos têm ordens \(2,3,\Delta\); como \(\Delta\ge7\), a maior ordem de subgrupo finito recupera \(\Delta\). A abelianização \(C_P\) recupera \(P\).

A caracteristicidade do centro e a classificação por \(H^2\), junto à realização geométrica dos automorfismos do orbifold, reduzem a ação em cohomologia a \(\{+I,-I\}\). A Etapa 550 mostra que, quando os dois sinais são admissíveis, as órbitas são disjuntas. Portanto, para parâmetros fixos, o sinal normalizado é necessário e suficiente.

## 3. Critério aritmético para admissibilidade dos sinais

Com \(P>0\), \(p=P\), e
\[
p-6q=s\Delta,
\]
temos
\[
q_s=\frac{P-s\Delta}{6}.
\]
O sinal \(s\) é admissível exatamente quando
\[
6\mid(P-s\Delta)
\quad\text{e}\quad
\gcd(q_s,\Delta)=1.
\]
Esta é a forma mais segura e uniforme de decidir a existência de cada inclinação. A Etapa 547 demonstra a equivalência da segunda condição com a primitividade de \((p,q)\).

Nos casos não esféricos, se os dois sinais forem admissíveis, então \(g=\gcd(6,\Delta)\in\{3,6\}\), e as classes
\[
(1,P/g),\qquad(1,-P/g)
\]
têm órbitas de sinal disjuntas. Para \(\Delta=6\), os dois sinais são simultaneamente admissíveis exatamente quando \(36\mid P\). Na faixa hiperbólica, a condição geral de divisibilidade e coprimalidade acima decide os casos; não se deve substituir essa condição por um critério apenas de congruência.

## 4. Testes positivos e negativos

### 4.1 Positivo: dois sinais, mesmo grupo no regime esférico

Para \(\Delta=3\), \(P=9\), as inclinações normalizadas
\[
(9,1),\qquad(9,2)
\]
são primitivas e têm sinais opostos. As classes geradoras em \(H^2(B_3;C_9)\cong C_3\) são relacionadas por um automorfismo do núcleo finito. Logo os grupos totais são isomorfos. Isso mostra por que o sinal não deve ser exigido no ramo esférico.

### 4.2 Negativo: mesmo \((\Delta,P)\), grupos não isomorfos no hiperbólico

Para \((\Delta,P)=(9,3)\), as inclinações \((3,-1)\) e \((3,2)\) são primitivas. As classes \((1,1)\) e \((1,-1)\) em \(\mathbb Z_3\oplus\mathbb Z\) têm órbitas de sinal disjuntas. Portanto os grupos não são isomorfos.

### 4.3 Negativo: mesmo \((\Delta,P)\), grupos não isomorfos no euclidiano

Para \((\Delta,P)=(6,36)\), as inclinações \((36,5)\) e \((36,7)\) são primitivas. As classes \((1,6)\) e \((1,-6)\) em \(\mathbb Z_6\oplus\mathbb Z\) têm órbitas de sinal disjuntas. Portanto os grupos não são isomorfos.

## 5. Quadro de decisão

| Regime | Invariantes que recuperam o ramo | Critério de isomorfismo |
|---|---|---|
| \(\Delta=0\) | centro trivial; grupo \(C_2*C_3\) | caso único |
| \(\Delta=1\) | grupo cíclico \(C_P\) | mesmo \(P\) |
| \(2\le\Delta\le5\) | \(G/Z(G)\) finito de ordem \(6,12,24,60\); \(|Z(G)|=2P\) | mesmo \((\Delta,P)\) |
| \(\Delta=6,\ P>0\) | quociente euclidiano; \(G_{\rm ab}=C_P\) | mesmo \((P,s)\) |
| \(\Delta=6,\ P=0\) | quociente euclidiano; \(G_{\rm ab}=\mathbb Z\) | caso longitudinal único |
| \(\Delta\ge7\) | quociente hiperbólico; maior ordem finita \(\Delta\); \(G_{\rm ab}=C_P\) | mesmo \((\Delta,P,s)\) |

O sinal \(s\) é calculado depois de normalizar \(p=P>0\). Para \(p=0\), a normalização é \(q=1\) e não se define \(s\) como dado classificatório independente.

## 6. Dependências e força lógica

- **Necessidade dos parâmetros:** Etapa 560, apoiada nas apresentações, no centro característico e nos quocientes triangulares.
- **Suficiência esférica:** Etapas 532–533 e 559, com ação transitiva de automorfismos do núcleo finito sobre os geradores de \(H^2\).
- **Suficiência euclidiana:** Etapa 551, com Bieberbach, normalizador afim e ação por sinal em \(H^2\).
- **Suficiência hiperbólica:** Etapas 548–550 e 559, com realização geométrica de automorfismos do orbifold e ação por sinal.
- **Ramo redutível:** Etapa 553, via Moser e Seifert–van Kampen.
- **Admissibilidade aritmética:** Etapa 547 e verificadores das Etapas 550, 551 e 560.

A classificação por \(H^2\) é aplicada somente depois de demonstrar que o núcleo usado é característico: no ramo esférico, \(N=\langle h^2\rangle\) é o único subgrupo de ordem \(P\) no centro cíclico de ordem \(2P\); nos ramos euclidiano e hiperbólico, o núcleo é o centro infinito cíclico. Não se afirma que esse argumento valha para extensões centrais arbitrárias.

## 7. Limites e ressalvas

1. O resultado é um teorema de isomorfismo abstrato dos grupos fundamentais dentro da família e convenções declaradas.
2. Não implica que variedades com grupos fundamentais isomorfos sejam homeomorfas.
3. A CI verifica a aritmética finita e a implementação; não prova os teoremas de Moser, Brown, Bieberbach nem a realização geométrica dos automorfismos.
4. A conclusão depende das provas topológicas e cohomológicas registradas nas etapas citadas. Uma auditoria editorial independente das fontes continua necessária antes de submissão.
5. Não há reivindicação de originalidade ou prioridade.

## Conclusão

A classificação global fica consolidada em quatro ramos. A exceção \(\Delta=0\) é o único preenchimento redutível; \(\Delta=1\) produz grupos cíclicos; \(2\le\Delta\le5\) são classificados por \((\Delta,P)\); e, para \(\Delta\ge6\) com \(P>0\), o sinal normalizado da inclinação também integra o invariante quando os dois sinais são admissíveis. A inclinação longitudinal \(P=0\) é única.

A Etapa 561 não encerra o estudo de teoria dos nós. Ela encerra apenas esta síntese do critério de isomorfismo de grupos fundamentais, sujeita à auditoria bibliográfica e à revisão independente dos argumentos geométricos.

## Próxima etapa

Etapa 562: iniciar a trilha visual e combinatória dos diagramas, formalizando diagramas planares, cruzamentos, orientação, movimentos de Reidemeister I–III e equivalência por isotopia ambiente. Começar com o nó trivial e o enlace de Hopf, usando verificadores de incidência e não apenas desenhos ilustrativos.

## Homologação

CI aprovada: execução `49626796366`, job `verify` concluído com `success`. O verificador auditou 320.000 pares de parâmetros, 5.397 casos com dois sinais primitivos e 118.628 inclinações primitivas enumeradas. Foram confirmados o exemplo esférico positivo, os exemplos euclidiano e hiperbólico negativos e as três fronteiras excepcionais. A primeira execução detectou uma hipótese excessiva no próprio verificador (que excluía casos esféricos com dois sinais); a condição foi corrigida para refletir a ação de unidades do núcleo finito, e a execução subsequente passou.
