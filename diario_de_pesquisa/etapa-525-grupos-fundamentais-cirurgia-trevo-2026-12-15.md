# Etapa 525 — grupos fundamentais das cirurgias no trevo — 15/12/2026

## Objetivo

Obter uma apresentação explícita de \(\pi_1\) após cirurgia de Dehn no nó trevo e relacionar o quociente pelo subgrupo da fibra regular aos grupos triangulares \((2,3,\Delta)\).

## Convenções e apresentação do exterior

Usamos
\[
G_K=\langle a,b\mid a^2=b^3\rangle,
\qquad h=a^2=b^3.
\]
O elemento \(h\) é central. Escolhemos a convenção periférica
\[
\mu=ab^{-1},\qquad \lambda=h\mu^{-6}.
\]
A abelianização envia \(a\mapsto3\), \(b\mapsto2\), de modo que \(\mu\mapsto1\), \(h\mapsto6\) e \(\lambda\mapsto0\). Assim, \(\mu\) é meridiano e \(\lambda\) é longitude preferida nessa convenção. A inversão simultânea de orientações pode alterar sinais, sem mudar as conclusões geométricas.

## Relação de preenchimento

A cirurgia de inclinação primitiva \(p\mu+q\lambda\), com \(\gcd(p,q)=1\), impõe
\[
\mu^p\lambda^q=1.
\]
Como \(h\) é central e \(\lambda=h\mu^{-6}\), segue
\[
\boxed{\mu^{p-6q}h^q=1.}
\]
Logo, para \(\Delta=|p-6q|>0\), uma apresentação é
\[
\pi_1(M_{p/q})=
\langle a,b\mid a^2=b^3,\ (ab^{-1})^{p-6q}(a^2)^q=1\rangle.
\]
Equivalentemente, usando \(h\) explicitamente:
\[
\langle a,b,h\mid a^2=h,\ b^3=h,\ [h,a]=[h,b]=1,\ (ab^{-1})^{p-6q}h^q=1\rangle.
\]

## Quociente pela fibra e grupo triangular

Ao impor adicionalmente \(h=1\), obtemos o quociente
\[
\pi_1(M_{p/q})/\langle h\rangle
\cong
\langle A,B\mid A^2=B^3=(AB^{-1})^\Delta=1\rangle,
\]
o grupo triangular orientado de tipo \((2,3,\Delta)\), para \(\Delta>0\). Isso identifica o grupo orbifold da base; não determina sozinho a extensão central completa nem o grupo fundamental total.

- \(\Delta=1\): grupo trivial (o cone de ordem 1 é omitido).
- \(\Delta=2\): grupo triangular esférico isomorfo a \(S_3\).
- \(\Delta=3,4,5\): grupos tetraédrico \(A_4\), octaédrico \(S_4\) e icosaédrico \(A_5\), respectivamente.
- \(\Delta=6\): grupo triangular euclidiano, infinito e virtualmente \(\mathbb Z^2\).
- \(\Delta\ge7\): grupo triangular hiperbólico.

O elemento \(h\) é central na apresentação total e representa a fibra regular. A ordem de sua imagem e a estrutura exata da extensão dependem dos parâmetros de preenchimento; não se deve concluir que o centro do grupo total seja sempre infinito cíclico. Para os casos esféricos, a geometria esférica implica grupo fundamental finito.

## Inclinação paralela à fibra

Se \(\Delta=0\), então \(p=6q\). A primitividade força \((p,q)=(6,1)\) ou \((-6,-1)\). A relação de preenchimento reduz-se a \(h^q=1\), isto é, mata a fibra regular. Esse preenchimento é singular para a descrição Seifert anterior e fica separado da classificação triangular com multiplicidade \(\Delta>0\).

## Verificador

O arquivo scripts/trefoil_fundamental_groups_stage525.py verifica a relação algébrica de preenchimento, os tipos dos grupos triangulares em cada faixa e os casos de inclinação paralela à fibra. A varredura finita é teste de consistência aritmética; não substitui a demonstração da apresentação do grupo.

## Referências preliminares

- D. Rolfsen, *Knots and Links*, para grupos de nós, sistemas periféricos e cirurgias de Dehn.
- P. Orlik, *Seifert Manifolds*, para grupos fundamentais e fibragens de Seifert.
- W. P. Thurston, *The Geometry and Topology of Three-Manifolds*, para grupos triangulares e geometrias de Seifert.

Conferir edição, páginas e convenções de orientação antes de citação formal. A apresentação periférica deve ser cotejada com a convenção adotada no texto-base. Não há alegação de originalidade.

## Homologação

Aguardar CI.
