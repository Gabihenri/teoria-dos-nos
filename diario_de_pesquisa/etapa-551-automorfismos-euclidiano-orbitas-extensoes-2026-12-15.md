# Etapa 551 — automorfismos do grupo triangular euclidiano e órbitas das extensões — 15/12/2026

## Objetivo

Tratar separadamente \(\Delta=6\), quando
\[
\Gamma_6=\langle x,y,z\mid x^2=y^3=z^6=xyz=1\rangle
\]
é o grupo triangular euclidiano orientado, também conhecido como grupo de wallpaper \(p6\). Determinar seus automorfismos abstratos, a ação em \(H^2(\Gamma_6;\mathbb Z)\) e as consequências para as cirurgias primitivas.

## 1. Estrutura cristalográfica

A igualdade
\[
\frac12+\frac13+\frac16=1
\]
realiza \(\Gamma_6\) como grupo discreto de isometrias orientadas do plano. Seu subgrupo de translações \(\Lambda\cong\mathbb Z^2\) é normal e de índice finito, e o quociente de holonomia é cíclico de ordem seis:
\[
1\longrightarrow\Lambda\longrightarrow\Gamma_6
\longrightarrow C_6\longrightarrow1.
\]
Escolhendo uma base hexagonal, a ação de um gerador da holonomia é
\[
R=\begin{pmatrix}0&-1\\1&1\end{pmatrix},
\qquad R^6=I.
\]
O subgrupo de translações é característico: pelo primeiro teorema de Bieberbach ele é o único subgrupo normal abeliano maximal da estrutura cristalográfica. Assim, todo automorfismo abstrato preserva \(\Lambda\) e induz uma matriz integral que normaliza \(\langle R\rangle\).

## 2. Normalizador integral e automorfismos

O normalizador de \(\langle R\rangle\) em \(GL_2(\mathbb Z)\) é
\[
N_{GL_2(\mathbb Z)}(\langle R\rangle)
=\langle R,S\rangle,
\qquad
S=\begin{pmatrix}1&1\\0&-1\end{pmatrix},
\]
com
\[
S^2=I,\qquad SRS^{-1}=R^{-1}.
\]
Identificando Λ com os inteiros de Eisenstein Z[ζ₆], a matriz R é multiplicação por ζ₆. Uma matriz integral que comuta com R é multiplicação por uma unidade de Z[ζ₆]; as unidades são exatamente ±1, ±ζ₆, ±ζ₆², formando C₆. Uma matriz que conjuga R a R⁻¹ é a conjugação complexa seguida da multiplicação por uma dessas unidades. Logo o normalizador inteiro é exatamente ⟨R,S⟩≅D₁₂, e o centralizador é ⟨R⟩≅C₆.

A parte \(\langle R\rangle\) corresponde a conjugação por rotações já pertencentes a \(\Gamma_6\), portanto é interior. Não aparecem classes adicionais vindas de translações fracionárias: \(\det(R-I)=1\), de modo que \((R-I)\Lambda=\Lambda\), e a classe de cociclo de translação é trivial. Pelo segundo teorema de Bieberbach, os automorfismos abstratos são realizados por conjugação afim. Consequentemente,
\[
\operatorname{Out}(\Gamma_6)\cong C_2.
\]
Um representante não trivial é a reflexão \(S\), que inverte a orientação do plano. Logo a ação exterior em cohomologia é gerada pela identidade e por essa reflexão.

**Cuidado:** o grupo abstrato possui mais automorfismos do que o caso hiperbólico, mas os seis elementos do centralizador são interiores. Portanto não se deve confundir \(D_{12}\), que descreve o normalizador linear, com \(\operatorname{Out}(\Gamma_6)\).

## 3. Cohomologia global das extensões centrais

A matriz integral de mudanças de levantamento é a mesma matriz de apresentação:
\[
A_6=
\begin{pmatrix}
1&1&1\\
2&0&0\\
0&3&0\\
0&0&6
\end{pmatrix}.
\]
O máximo divisor comum dos menores de ordem 1 é 1; o dos menores de ordem 2 também é 1; e o dos menores de ordem 3 é
\[
\gcd(6,12,18,36)=6.
\]
Logo a forma normal de Smith fornece
\[
\boxed{H^2(\Gamma_6;\mathbb Z)
\cong\operatorname{coker}(A_6)
\cong\mathbb Z\oplus\mathbb Z_6.}
\]
A conclusão também concorda com o cálculo de cohomologia dos grupos cristalográficos planos; a referência de Hughes registra que os grupos de wallpaper euclidianos têm cohomologia conhecida, embora o artigo concentre o cálculo detalhado nos casos NEC não euclidianos.

Nas coordenadas uniformes da etapa 546, para \(\Delta=6\), temos \(L=6\), \(g=6\), e
\[
\tau(d,a,b,c)=3a+2b\pmod6,
\qquad
\nu(d,a,b,c)=-6d+3a+2b+c.
\]
Assim \([v]\mapsto(\tau(v),\nu(v))\) identifica o cokernel com \(\mathbb Z_6\oplus\mathbb Z\).

## 4. Ação dos automorfismos no cokernel

A reflexão induz no vetor de extensão \(v=(d,a,b,c)\) a transformação integral já verificada na etapa 542:
\[
T_6(d,a,b,c)=(a,a,-b,6d-c).
\]
Ela preserva a rede de mudanças de levantamento e satisfaz
\[
T_6(v)+v=a(1,2,0,0)+d(1,0,0,6).
\]
Portanto, no cokernel,
\[
[T_6(v)]=-[v].
\]
Os automorfismos interiores agem trivialmente em cohomologia. A ação de \(\operatorname{Out}(\Gamma_6)\) é, então, exatamente \(\{+I,-I\}\). A inversão do núcleo central \(h\mapsto h^{-1}\) também multiplica a classe por \(-1\); combinando ambas as ações, a órbita possível continua sendo
\[
\boxed{\{[e],-[e]\}.}
\]

Pela classificação das extensões centrais por \(H^2\), a igualdade após essa ação é suficiente para equivalência das extensões e, portanto, para isomorfismo dos grupos totais. Reciprocamente, o centro do grupo total é característico (etapa 543), de modo que qualquer isomorfismo total induz exatamente uma equivalência desse tipo. Portanto a órbita de sinal é o critério necessário e suficiente também neste caso euclidiano.

## 5. Cirurgias primitivas em \(\Delta=6\)

A relação é
\[
p-6q=6s,\qquad s\in\{\pm1\}.
\]
A primitividade equivale a \(\gcd(q,6)=1\).

### Caso \(p=0\)

A equação força \(q=-s\), logo \(q=\pm1\). Os dois pares são negativos um do outro e representam a mesma inclinação não orientada. Na classe
\[
e=(0,1,-1,sq)
\]
temos \(sq=-1\), independentemente da escolha do representante, e as coordenadas são
\[
(\tau,\nu)=(1,0).
\]
Assim há uma única classe de extensão para a cirurgia primitiva com \(p=0\).

### Caso \(P=|p|>0\)

Escolha \(p=P\). Para cada sinal,
\[
q_s=\frac P6-s.
\]
A condição de primitividade é
\[
6\mid P,\qquad \gcd(P/6-s,6)=1.
\]
A classe cirúrgica nas coordenadas da etapa 546 é
\[
\boxed{(\tau,\nu)=\left(1,s\frac P6\right)
\in\mathbb Z_6\oplus\mathbb Z.}
\]

Os dois sinais são simultaneamente primitivos se e somente se
\[
\frac P6-1\quad\text{e}\quad\frac P6+1
\]
são ambos coprimos com 6. Verificando as seis classes módulo 6, isso ocorre exatamente quando
\[
\boxed{36\mid P.}
\]
Se \(P=36m\), as duas classes são \((1,6m)\) e \((1,-6m)\). Suas órbitas de sinal são disjuntas, pois a inversão simultânea leva a primeira coordenada torsional \(1\) a \(-1\equiv5\pmod6\), nunca a \(1\). Logo os dois grupos totais não são isomorfos. Se apenas um sinal é primitivo, há uma única classe cirúrgica admissível para os dados \((6,P)\).

## 6. Teorema para o caso euclidiano

Para a família primitiva de cirurgias com \(\Delta=6\), a órbita conjunta por sinal em
\[
H^2(\Gamma_6;\mathbb Z)\cong\mathbb Z_6\oplus\mathbb Z
\]
é necessária e suficiente para isomorfismo abstrato dos grupos totais.

Em particular:
- \(p=0,q=\pm1\) fornece uma única classe, \((1,0)\);
- para \(P=|p|>0\), existe sinal admissível exatamente quando \(6\mid P\) e \(\gcd(P/6-s,6)=1\);
- os dois sinais são admissíveis exatamente quando \(36\mid P\), e nesse caso suas órbitas conjuntas são distintas.

O argumento usa o centro característico, a classificação cristalográfica dos automorfismos e a classificação de extensões centrais. Não se estende por analogia automática a outras famílias de grupos euclidianos.

## 7. Verificação computacional

O verificador:
- confirma as identidades de \(R\) e \(S\), incluindo \(SRS^{-1}=R^{-1}\);
- calcula o normalizador candidato gerado por \(R,S\) e verifica as relações diedrais;
- verifica os menores de \(A_6\) e os fatores de Smith;
- testa a ação integral \(T_6\) nas relações e no cokernel;
- enumera \(P\) numa faixa finita, verifica as inclinações primitivas e o critério \(36\mid P\) para a ocorrência dos dois sinais;
- confirma o caso \(p=0\) e a disjunção das órbitas para os sinais duplos.

A enumeração verifica consequências aritméticas finitas; a classificação dos automorfismos usa Bieberbach, e a suficiência usa o teorema de classificação das extensões centrais.

## Limites e referências

- O caso euclidiano \(\Delta=6\) é tratado separadamente; os resultados hiperbólicos da etapa 550 não foram usados como substituto da análise cristalográfica.
- Os casos esféricos \(1\le\Delta\le5\) permanecem cobertos pelas etapas 531–533.
- Não se afirma classificação de homeomorfismo dos espaços de cirurgia, apenas isomorfismo abstrato dos grupos fundamentais da família.
- Não há alegação de originalidade ou prioridade; a bibliografia do projeto continua preliminar e sujeita a auditoria.

Referências:
1. Bieberbach, L. — teoremas de cristalografia sobre o subgrupo de translações e realização afim dos isomorfismos; ver a exposição do segundo teorema em Dekimpe et al., referência abaixo.
2. Dekimpe, K. et al. — “The Reidemeister zeta function of crystallographic groups”, para a formulação do segundo teorema de Bieberbach e o normalizador linear.
3. Hughes, S. — “Cohomology of Fuchsian groups and non-Euclidean crystallographic groups”, *manuscripta mathematica* 170 (2023), 659–676, DOI 10.1007/s00229-022-01369-z. O artigo observa que os cálculos cohomológicos dos 17 grupos de wallpaper são conhecidos; a fórmula integral desta etapa também é verificada diretamente pelo cokernel de \(A_6\).

## Conclusão

O grupo triangular euclidiano tem subgrupo de translações característico \(\mathbb Z^2\), holonomia \(C_6\), normalizador linear \(D_{12}\) e grupo exterior \(C_2\). A ação exterior em \(H^2\) é por sinal, e a inversão do núcleo também só acrescenta sinal. A órbita de sinal é, portanto, o critério necessário e suficiente para a família de extensões centrais considerada em \(\Delta=6\). A aritmética primitiva mostra a exceção única \(p=0,q=\pm1\) e a condição exata \(36\mid |p|\) para a coexistência dos dois sinais positivos.

## Próxima etapa

Fechar a trilha de classificação das extensões: comparar os resultados esférico, euclidiano e hiperbólico, explicitar os domínios de validade e verificar se resta algum caso primitivo excepcional. Depois iniciar a síntese geral no diário e no índice mestre, sem declarar o estudo encerrado antes da auditoria final dos diagramas de Reidemeister, nó trivial, enlace de Hopf e invariantes de Alexander e Jones.

## Homologação

CI aprovada: execução `49621283328`, job `verify` concluído com `success`.
