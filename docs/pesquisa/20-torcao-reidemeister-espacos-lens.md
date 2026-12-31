# Torção de Reidemeister dos espaços lens: cálculo celular explícito

## 1. Objetivo e convenções

O capítulo 19 apresentou a classificação dos espaços lens e apontou a torção de Reidemeister como o invariante que recupera informação perdida por \(\pi_1\) e \(H_1\). Aqui calculamos a torção para uma estrutura celular padrão.

Adotamos a ação
\[
t\cdot(z_1,z_2)=(\zeta z_1,\zeta^q z_2),\qquad
\zeta=e^{2\pi i/p},\quad \zeta^p=1,
\]
com \(\gcd(p,q)=1\), e \(L(p,q)=S^3/\langle t\rangle\). Seja \(r\) o inverso de \(q\) módulo \(p\):
\[
qr\equiv1\pmod p.
\]
As fórmulas de torção dependem de convenções de orientação, base celular e definição (cadeias ou cocadeias). Fixamos a convenção explicitada abaixo; outras fontes podem apresentar o inverso ou uma unidade equivalente.

## 2. Estrutura celular e cadeia no recobrimento universal

A estrutura CW padrão de \(L(p,q)\) tem uma célula em cada dimensão \(0,1,2,3\). No recobrimento universal \(S^3\), cada célula se levanta em uma órbita de \(p\) células. Orientando os levantamentos de modo compatível com a ação cíclica, o complexo de cadeias livres sobre o anel de grupo \(\mathbb Z[C_p]\) é
\[
0\longrightarrow \mathbb Z[C_p]
\xrightarrow{\;1-t^r\;}
\mathbb Z[C_p]
\xrightarrow{\;N\;}
\mathbb Z[C_p]
\xrightarrow{\;1-t\;}
\mathbb Z[C_p]\longrightarrow0,
\]
onde
\[
N=1+t+t^2+\cdots+t^{p-1}.
\]
A ordem dos módulos é \(C_3,C_2,C_1,C_0\). A identidade
\[
(1-t)N=N(1-t^r)=0
\]
em \(\mathbb Z[C_p]\) confirma que as composições de fronteiras são nulas.

## 3. Coeficientes locais e aciclicidade

Escolha um inteiro \(n\) com \(\gcd(n,p)=1\) e a representação unidimensional
\[
\rho_n:C_p\to\mathbb C^\times,\qquad \rho_n(t)=\zeta^n.
\]
Tensorizando o complexo celular por \(\mathbb C\) via \(\rho_n\), obtemos
\[
0\longrightarrow\mathbb C
\xrightarrow{\;1-\zeta^{rn}\;}
\mathbb C
\xrightarrow{\;0\;}
\mathbb C
\xrightarrow{\;1-\zeta^n\;}
\mathbb C\longrightarrow0,
\]
pois
\[
\rho_n(N)=\sum_{j=0}^{p-1}\zeta^{nj}=0
\]
para \(n\not\equiv0\pmod p\).

Como \(\zeta^n\ne1\) e \(\zeta^{rn}\ne1\), as duas aplicações não nulas são isomorfismos. Logo o complexo é acíclico:
\[
H_*(L(p,q);\mathbb C_{\rho_n})=0.
\]
A condição de representação não trivial é essencial. Para a representação trivial, o complexo não é acíclico e a torção escalar acima não se aplica.

## 4. Cálculo da torção

Com a convenção de torção celular usada nas referências abaixo, o resultado é
\[
\boxed{\tau_n(L(p,q))=(1-\zeta^n)(1-\zeta^{rn}),\qquad qr\equiv1\pmod p.}
\]
A expressão pertence a \(\mathbb Q(\zeta)^\times\). A escolha de levantamentos e orientações das células altera a expressão por unidades permitidas, tipicamente \(\pm\zeta^k\). A mudança do gerador de \(C_p\) também permuta as representações \(\rho_n\). Por isso, o dado topológico relevante é a família de classes de torção, não uma expressão isolada com gerador e bases arbitrários.

A fórmula também pode aparecer como seu inverso em convenções que definem a torção de outra maneira. A comparação entre espaços deve sempre usar a mesma convenção.

## 5. Exemplo exato: \(L(7,1)\) e \(L(7,2)\)

Para \(p=7\), \(\zeta=e^{2\pi i/7}\).

- Se \(q=1\), então \(r=1\) e \(\tau_n=(1-\zeta^n)^2\).
- Se \(q=2\), então \(r=4\), pois \(2\cdot4\equiv1\pmod7\), e \(\tau_n=(1-\zeta^n)(1-\zeta^{4n})\).

Os dois espaços têm grupo fundamental \(\mathbb Z/7\mathbb Z\) e a mesma homologia. Entretanto, as famílias de torção, consideradas com a ambiguidade de unidades e a permutação dos caracteres, são diferentes. Isso concorda com as órbitas modulares do capítulo 19:
\[
\mathcal O_7(1)=\{1,6\},\qquad
\mathcal O_7(2)=\{2,3,4,5\}.
\]
Assim, a torção detecta a informação do parâmetro \(q\) que não aparece em \(\pi_1\) ou \(H_1\).

## 6. Certificado algébrico em anéis ciclotômicos

O programa simulacoes/torcao_reidemeister_lens.py trabalha com polinômios de coeficientes inteiros módulo o polinômio ciclotômico \(\Phi_p(x)\). Isso representa exatamente o anel
\[
\mathbb Z[\zeta]\cong\mathbb Z[x]/(\Phi_p(x)),
\]
sem aproximações de ponto flutuante.

Para cada \(n\) coprimo com \(p\), o programa:
1. calcula \(r=q^{-1}\pmod p\);
2. forma \((1-x^n)(1-x^{rn})\);
3. reduz o polinômio módulo \(\Phi_p(x)\);
4. normaliza a órbita algébrica sob multiplicação por \(\pm x^k\);
5. compara as famílias para dois parâmetros.

A rotina testa o exemplo \(L(7,1)\) versus \(L(7,2)\). Ela verifica identidades em anéis ciclotômicos para exemplos finitos; não prova por si só o teorema geral de classificação nem substitui a demonstração de Reidemeister.

## 7. O que o cálculo prova — e o que não prova

- **Cálculo celular:** a cadeia com coeficientes locais e sua aciclicidade para caracteres não triviais são explícitos.
- **Fórmula clássica aplicada:** a expressão da torção decorre do complexo celular e da convenção de torção fixada.
- **Certificado computacional:** a redução em \(\mathbb Z[x]/(\Phi_p)\) é exata para os parâmetros testados.
- **Teorema topológico:** a classificação completa dos espaços lens continua sendo um resultado clássico; o programa não demonstra a necessidade e suficiência para todo \(p,q,q'\).
- **Limite:** não calculamos aqui a torção de uma triangulação arbitrária nem construímos difeomorfismos.

## Referências

- K. Reidemeister, “Homotopieringe und Linsenräume”, *Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg* 11 (1935), 102–109.
- J. Milnor, “Whitehead torsion”, *Bulletin of the American Mathematical Society* 72 (1966), 358–426.
- G. Massuyeau, *An introduction to the abelian Reidemeister torsion of three-dimensional manifolds*, notas de curso, seção sobre espaços lens.
- L. Nicolaescu, *The Reidemeister Torsion of 3-Manifolds*, De Gruyter, exemplo sobre torção de espaços lens.
- “Torsion of a lens space (1935)”, notas expositivas de Joan Porti, com o complexo celular e a fórmula clássica.
