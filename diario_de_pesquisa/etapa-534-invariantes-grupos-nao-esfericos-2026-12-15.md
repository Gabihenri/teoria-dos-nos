# Etapa 534 — invariantes dos grupos não esféricos — 15/12/2026

## Objetivo

Iniciar a classificação por isomorfismo para \(\Delta\ge6\), distinguindo invariantes que são efetivamente recuperáveis do grupo abstrato e evitando afirmar suficiência antes de classificar as extensões centrais infinitas.

## Hipóteses e apresentação

Mantemos inclinações primitivas \((p,q)\), \(\gcd(p,q)=1\), e
\[
\Delta=|p-6q|\ge6.
\]
A apresentação da etapa 525 fornece a sequência central de Seifert
\[
1\longrightarrow\langle h\rangle
\longrightarrow G_{p/q}
\longrightarrow \Gamma(2,3,\Delta)
\longrightarrow1,
\]
onde \(\Gamma(2,3,\Delta)\) é o grupo triangular orientado. Pela etapa 526,
\[
Z(G_{p/q})=\langle h\rangle\cong\mathbb Z
\qquad(\Delta\ge6).
\]
Assim, o centro é característico e qualquer isomorfismo entre dois grupos da família induz um isomorfismo dos quocientes triangulares.

## Recuperação de \(\Delta\) pelo quociente central

A característica orbifold da base é
\[
\chi_{\rm orb}=\frac12+\frac13+\frac1\Delta-1
=\frac1\Delta-\frac16.
\]

- Para \(\Delta=6\), \(\chi_{\rm orb}=0\) e \(\Gamma(2,3,6)\) é euclidiano, virtualmente \(\mathbb Z^2\).
- Para \(\Delta\ge7\), \(\chi_{\rm orb}<0\) e \(\Gamma(2,3,\Delta)\) é um grupo triangular hiperbólico.

Logo o quociente distingue \(\Delta=6\) de todos os casos \(\Delta\ge7\). Entre os casos hiperbólicos, os subgrupos finitos não triviais são conjugados a subgrupos dos estabilizadores cíclicos dos vértices de ordens \(2,3,\Delta\). Como \(\Delta\ge7\), a maior ordem de um subgrupo finito é exatamente \(\Delta\). Essa propriedade abstrata recupera \(\Delta\).

Portanto, dentro desta família,
\[
G_{p/q}\cong G_{p'/q'}
\quad\Longrightarrow\quad
\Delta=\Delta'.
\]

## Recuperação de \(|p|\) pela abelianização

A etapa 526 fornece
\[
H_1(M_{p/q};\mathbb Z)\cong
\begin{cases}
\mathbb Z/|p|\mathbb Z,&p\ne0,\\
\mathbb Z,&p=0.
\end{cases}
\]
Como a abelianização é invariante por isomorfismo de grupos, se \(p,p'\ne0\), a ordem de \(H_1\) recupera \(|p|\). Se \(p=0\), a primitividade força \(q=\pm1\), e
\[
\Delta=|0-6q|=6.
\]
Logo o caso \(p=0\) é o único caso da família com abelianização infinita e ocorre somente na fronteira euclidiana. Não pode ser confundido com nenhum caso \(p'\ne0\).

Concluímos a implicação necessária:
\[
\boxed{
G_{p/q}\cong G_{p'/q'}
\Longrightarrow
(\Delta,|p|)=(\Delta',|p'|)
\quad(\Delta,\Delta'\ge6).
}
\]

## O que ainda não foi provado

A implicação inversa não é estabelecida nesta etapa. Para prová-la, será necessário classificar as extensões centrais infinitas
\[
1\to\mathbb Z\to G\to\Gamma(2,3,\Delta)\to1
\]
e determinar precisamente a ação dos automorfismos do grupo triangular e da fibra sobre a classe de Euler. O número racional de Euler da fibragem depende de \(p/(6\Delta)\), mas não se deve concluir automaticamente que sua magnitude classifica o grupo abstrato sem demonstrar a correspondência entre classes de extensão e isomorfismos totais.

Em particular, esta etapa não afirma que os grupos de todas as inclinações com mesmo \((\Delta,|p|)\) sejam isomorfos. O caso \(\Delta=6,p=0\), de geometria \(E^3\), deve ser tratado separadamente do caso Nil (\(\Delta=6,p\ne0\)).

## Verificação computacional

O script percorre inclinações primitivas numa faixa finita, confirma a separação euclidiana/hiperbólica, verifica a fórmula de \(H_1\) e identifica os únicos casos primitivos com \(p=0\). Ele testa consequências aritméticas das fórmulas teóricas; não prova a classificação dos grupos triangulares nem a caracterização do centro.

## Referências e dependências

- Etapa 525: apresentação de cirurgia e quociente triangular.
- Etapa 526: centro infinito e homologia para \(\Delta\ge6\).
- W. P. Thurston, *The Geometry and Topology of Three-Manifolds*: grupos triangulares e geometrias de Seifert.
- P. Orlik, *Seifert Manifolds*: extensões centrais e invariantes de Euler.

As convenções periféricas e de orientação permanecem as fixadas na etapa 525. Não há alegação de novidade.

## Homologação

CI aprovada nas execuções `49613810634` e `49613801998`; job `verify` concluído com `success`.
