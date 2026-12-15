# Etapa 560 — reconstrução de \(\Delta\) e \(P=|p|\) a partir do grupo total — 15/12/2026

## Objetivo

Auditar independentemente se os parâmetros numéricos
\[
\Delta=|p-6q|,\qquad P=|p|
\]
são recuperáveis do grupo abstrato de uma cirurgia primitiva no trevo, incluindo a fronteira esférica \(\Delta=1\), a transição euclidiana \(\Delta=6\), a faixa hiperbólica e o caso redutível \(\Delta=0\).

É essencial distinguir duas perguntas:
1. os invariantes do grupo recuperam \(\Delta\) e \(P\)?
2. o par \((\Delta,P)\) classifica sozinho o grupo?

A primeira resposta é afirmativa dentro da família. A segunda é negativa em parte dos regimes euclidiano e hiperbólico: quando os dois sinais cirúrgicos são primitivos, as classes de extensão podem pertencer a órbitas distintas.

## 1. Parâmetros e primitividade

Mantemos a inclinação primitiva \((p,q)\), com \(\gcd(p,q)=1\), e
\[
p-6q=s\Delta,\qquad s\in\{\pm1\}.
\]
A Etapa 547 provou
\[
\gcd(p,q)=1\iff\gcd(q,\Delta)=1.
\]
Para \(P=|p|>0\), escolhemos \(p=P\) por inversão simultânea do par. Então, para cada sinal,
\[
q_s=\frac{P-s\Delta}{6},
\]
e esse sinal é admissível precisamente quando o quociente é inteiro e \(\gcd(q_s,\Delta)=1\).

Se \(p=0\), a primitividade força \(q=\pm1\) e \(\Delta=6\). Se \(\Delta=0\), a primitividade força \((p,q)=(6,1)\) ou \((-6,-1)\), que são a mesma inclinação não orientada.

## 2. Recuperação de \(\Delta\) pelo quociente característico

Para \(\Delta\ge1\), a Etapa 543 demonstrou
\[
Z(G_{p/q})=\langle h\rangle.
\]
O centro é característico. Portanto, o quociente \(G/Z(G)\) é um invariante abstrato do grupo total e é precisamente o grupo triangular orientado
\[
\Gamma_\Delta=\langle x,y,z\mid
x^2=y^3=z^\Delta=xyz=1\rangle.
\]

O tipo abstrato do quociente recupera \(\Delta\) sem ambiguidade:

| \(\Delta\) | Quociente | Invariante de recuperação |
|---:|---|---|
| 1 | trivial | ordem 1 |
| 2 | \(S_3\) | ordem 6 |
| 3 | \(A_4\) | ordem 12 |
| 4 | \(S_4\) | ordem 24 |
| 5 | \(A_5\) | ordem 60 |
| 6 | triangular euclidiano | infinito, virtualmente \(\mathbb Z^2\) |
| \(\ge7\) | triangular hiperbólico | maior ordem de subgrupo finito é \(\Delta\) |

Para \(1\le\Delta\le5\), as ordens do quociente são
\[
1,6,12,24,60,
\]
todas distintas. Para \(\Delta=6\), o quociente é cristalográfico e virtualmente \(\mathbb Z^2\), enquanto para \(\Delta\ge7\) é um grupo triangular hiperbólico não elementar, não virtualmente abeliano. Na faixa hiperbólica, todo subgrupo finito é conjugado a um subgrupo de um estabilizador cônico de ordem \(2,3\) ou \(\Delta\); como \(\Delta\ge7\), a maior ordem é exatamente \(\Delta\).

Logo, se dois grupos totais não excepcionais são isomorfos, os quocientes pelos centros também são isomorfos e necessariamente
\[
\boxed{\Delta=\Delta'.}
\]

## 3. Recuperação de \(P=|p|\)

Depois de recuperar \(\Delta\), usamos um invariante independente, cuja forma varia por regime.

### 3.1 Fronteira esférica \(\Delta=1\)

O grupo total é cíclico:
\[
G_{p/q}\cong C_P,\qquad Z(G)=G.
\]
Assim,
\[
\boxed{P=|G|=|Z(G)|.}
\]
O caso \(P=1\) é o grupo trivial; não deve ser descartado como exceção algébrica. A razão \(|G|/|Z(G)|=1\) o distingue dos quatro grupos triangulares esféricos não triviais.

### 3.2 Esférico \(2\le\Delta\le5\)

A fibra central tem ordem \(2P\), então
\[
\boxed{P=\frac{|Z(G)|}{2}.}
\]
A ordem do quociente central recupera \(\Delta\), e a ordem do centro recupera \(P\).

### 3.3 Euclidiano e hiperbólico \(\Delta\ge6\)

O centro é infinito cíclico. A abelianização da cirurgia, calculada na Etapa 526, é
\[
G_{\rm ab}\cong
\begin{cases}
\mathbb Z,&P=0,\\
C_P,&P>0.
\end{cases}
\]
Logo a abelianização recupera \(P\): a ordem do grupo cíclico finito quando \(P>0\), ou o tipo infinito cíclico quando \(P=0\). A primitividade mostra que \(P=0\) só ocorre em \(\Delta=6\), com \(q=\pm1\).

Concluímos que, dentro da família com \(\Delta\ge1\), os invariantes abstratos recuperam unicamente o par numérico \((\Delta,P)\).

## 4. O caso redutível \(\Delta=0\)

A fibra antiga é morta e a Etapa 553 identificou
\[
G_{6/1}\cong C_2*C_3.
\]
Esse grupo é infinito, não abeliano, tem centro trivial e abelianização \(C_6\). Portanto não é confundido com nenhum dos casos \(\Delta\ge1\), cujos centros são não triviais, exceto o caso \(\Delta=1,P=1\), que é trivial e finito.

Assim, a família completa fica particionada intrinsecamente:
- \(\Delta=0\): grupo infinito não abeliano com centro trivial;
- \(\Delta=1,P=1\): grupo trivial;
- \(\Delta=1,P>1\): grupo cíclico finito não trivial;
- \(2\le\Delta\le5\): grupos finitos com quocientes centrais esféricos não triviais;
- \(\Delta=6\): centro infinito cíclico e quociente euclidiano;
- \(\Delta\ge7\): centro infinito cíclico e quociente hiperbólico.

## 5. Limite crucial: \((\Delta,P)\) não é sempre um classificador completo

As etapas 547, 550, 551 e 559 mostram que, para \(\Delta\ge6\), a classe de extensão deve ser considerada sob a órbita conjunta de sinal. Se apenas um sinal é primitivo, há uma única classe admissível para \((\Delta,P)\). Mas se ambos os sinais são primitivos, as duas classes podem ter órbitas disjuntas e os grupos totais não são isomorfos.

### Exemplo hiperbólico

Tome \(\Delta=9\), \(P=3\). Os dois sinais dão:
\[
s=+1:\quad q=-1,\quad (p,q)=(3,-1);
\]
\[
s=-1:\quad q=2,\quad (p,q)=(3,2).
\]
Ambos são primitivos. Como \(g=\gcd(6,9)=3\), as classes em \(H^2\cong\mathbb Z_3\oplus\mathbb Z\) são
\[
(1,1),\qquad(1,-1).
\]
As órbitas de sinal são
\[
\{(1,1),(2,-1)\},\qquad
\{(1,-1),(2,1)\},
\]
disjuntas. Pela Etapa 550, e pela distinção entre equivalência de extensões e isomorfismo total formalizada na Etapa 559, os grupos não são isomorfos.

### Exemplo euclidiano

Tome \(\Delta=6\), \(P=36\). Os dois sinais dão \(q=5\) e \(q=7\), ambos primitivos. Em \(H^2(\Gamma_6;\mathbb Z)\cong\mathbb Z_6\oplus\mathbb Z\), as classes são
\[
(1,6),\qquad(1,-6),
\]
com órbitas de sinal disjuntas. Pela Etapa 551, os grupos totais também não são isomorfos.

Portanto:
\[
\boxed{\text{\((\Delta,P)\) recupera os parâmetros, mas não classifica sempre o grupo.}}
\]
O classificador completo nos regimes \(\Delta\ge6,P>0\) inclui a órbita da classe de extensão, ou, equivalentemente, o sinal admissível módulo a ação conjunta já calculada. Para \(1\le\Delta\le5\), essa condição adicional é automática; para \(\Delta=6,P=0\), há uma única inclinação primitiva não orientada.

## 6. Teorema de reconstrução

Para qualquer grupo \(G_{p/q}\) da família de cirurgias primitivas do trevo:

1. Se \(\Delta=0\), \(G\cong C_2*C_3\), com centro trivial.
2. Se \(\Delta\ge1\), o centro é característico e \(G/Z(G)\cong\Gamma_\Delta\), que recupera \(\Delta\).
3. Uma vez conhecido \(\Delta\), o tamanho do centro (para \(\Delta\le5\)) ou a abelianização (para \(\Delta\ge6\)) recupera \(P=|p|\).
4. Para decidir isomorfismo entre dois grupos com os mesmos \((\Delta,P)\), é ainda necessário aplicar a classificação de órbitas da classe de extensão nos regimes euclidiano e hiperbólico.

A etapa não reivindica um novo teorema de classificação topológica das variedades. O resultado é sobre invariantes abstratos e isomorfismos dos grupos fundamentais dentro da família especificada.

## 7. Auditoria computacional

O verificador associado:
- enumera inclinações primitivas em faixa simétrica e reconstrói \((\Delta,P)\);
- confirma a unicidade dos invariantes dos quocientes para \(1\le\Delta\le300\);
- verifica a fronteira \(\Delta=0\);
- verifica o caso trivial \(\Delta=1,P=1\);
- reproduz os exemplos de duas órbitas para \((9,3)\) e \((6,36)\).

A enumeração é uma auditoria finita das fórmulas. As provas de recuperação abstrata dependem das etapas 526, 533, 543 e 553; a distinção de órbitas depende das etapas 547, 550, 551 e 559.

## 8. Conclusão e estado da classificação

A recuperação de \(\Delta\) e \(P\) a partir do grupo total está demonstrada em todos os regimes, com o ramo \(\Delta=0\) separado. Não foi encontrada colisão entre valores distintos de \(\Delta\) ou \(P\) dentro dos invariantes recuperadores.

Foi, porém, explicitada uma distinção essencial: os parâmetros numéricos não formam sozinhos um classificador completo nos casos em que dois sinais primitivos produzem órbitas cohomológicas disjuntas. A classificação global deve preservar a terceira informação — a órbita da classe de extensão — exatamente como a síntese da Etapa 552 já exigia.

## Próxima etapa

Etapa 561: auditoria final de consistência do teorema global de isomorfismo de grupos fundamentais, consolidando em um único enunciado os ramos \(\Delta=0\), \(1\le\Delta\le5\), \(\Delta=6\) e \(\Delta\ge7\), com exemplos positivos e negativos, hipóteses explícitas e dependências de cada resultado. Em seguida, retomar a trilha geométrica dos diagramas e movimentos de Reidemeister, sem declarar encerrado o estudo de teoria dos nós.

## Homologação

CI aprovada: execução `49626180210`, job `verify` concluído com `success`. O verificador auditou 13.000+ inclinações primitivas em faixa simétrica, a recuperação dos parâmetros, a separação dos quocientes até \(\Delta=300\), o ramo \(\Delta=0\) e os exemplos de órbitas duplas.
